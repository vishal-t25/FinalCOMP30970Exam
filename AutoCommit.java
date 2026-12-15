// AutoCommit.java
// Commits all souce code files in the current Git repository every 10-20 seconds.
//
// Run from the ROOT of the repository (needs JDK 11+ and git on the PATH):
//   java AutoCommit.java
// Stop with Ctrl+C. Works the same on macOS, Linux and Windows.
//
// Optional: java AutoCommit.java <minSeconds> <maxSeconds>   (default 10 20)
//
// Commits are built with plumbing commands (read-tree / update-index / write-tree /
// commit-tree / update-ref) on a private index, so deleted files, odd file names and
// the user's own staged changes are handled identically on every platform and git version.

import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Random;

public class AutoCommit {

  // Which files are committed. No shell is involved, so the patterns reach git unexpanded.
  // "*.scala" matches at any depth; files ignored by .gitignore (e.g. target/) are never added.
  static final String[] PATTERNS = { "*.scala", "*.sc", "*.txt", "*.md", "*.yml", "*.java", "*.c", "*.h", "*.cc", "*.cpp", "*.cxx", "*.hpp", "*.hh", "*.hxx", "*.py", "*.csv", ".gitignore", "*.sbt" };

  static volatile boolean stopping = false;
  static volatile String exitReason = "JVM shutdown";   // overwritten by the signal handlers

  static final DateTimeFormatter CLOCK = DateTimeFormatter.ofPattern("HH:mm:ss");

  static final class Result {
    final int code; final String out;
    Result(int code, String out) { this.code = code; this.out = out; }
    int code() { return code; }
    String out() { return out; }
  }

  /** Run git with the given arguments, optional extra environment and optional stdin. */
  static Result gitEnv(Map<String, String> env, String stdin, String... args) throws Exception {
    List<String> cmd = new ArrayList<>();
    cmd.add("git");
    cmd.addAll(List.of(args));
    ProcessBuilder pb = new ProcessBuilder(cmd);
    if (env != null) pb.environment().putAll(env);
    pb.redirectErrorStream(true);
    Process p = pb.start();
    try (var in = p.getOutputStream()) {
      if (stdin != null) in.write(stdin.getBytes(StandardCharsets.UTF_8));
    }
    String out = new String(p.getInputStream().readAllBytes(), StandardCharsets.UTF_8);
    return new Result(p.waitFor(), out);
  }

  static Result git(String stdin, String... args) throws Exception { return gitEnv(null, stdin, args); }

  static void log(String msg) {
    System.out.println("[" + LocalTime.now().format(CLOCK) + "] " + msg);
  }

  /** Commit changed files matching PATTERNS, if any. On any git error, report and retry next cycle. */
  /** @param note appended to the commit message, or null. A non-null note (the final commit)
   *  forces a commit even when nothing changed, so the exit reason is always recorded. */
  static void commitOnce(boolean useFallbackIdentity, Path tmpIndex, String note) throws Exception {
    // Don't interfere with a merge, rebase, cherry-pick or revert in progress.
    for (String ref : new String[] { "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "REBASE_HEAD" }) {
      if (git(null, "rev-parse", "-q", "--verify", ref).code() == 0) {
        if (note != null) log("not committing (" + ref + " exists, operation in progress): " + note);
        return;
      }
    }

    // 1. Which matching files are new, modified or deleted? (-z: NUL-separated, no quoting)
    List<String> status = new ArrayList<>(List.of(
      "status", "--porcelain", "-z", "--untracked-files=all", "--no-renames", "--"));
    status.addAll(List.of(PATTERNS));
    Result st = git(null, status.toArray(new String[0]));
    if (st.code() != 0) { log("git status failed (will retry): " + st.out().trim()); return; }

    StringBuilder files = new StringBuilder();     // NUL-separated list of paths
    for (String entry : st.out().split("\0")) {
      if (entry.length() > 3) files.append(entry.substring(3)).append('\0');   // drop "XY "
    }
    if (files.length() == 0 && note == null) return; // nothing to commit

    // 2. Build the new tree in a private index: HEAD + exactly those files.
    //  update-index --add --remove takes literal paths: existing files are (re)added,
    //  missing ones are removed. No pathspec matching, so deletions can't fail.
    Map<String, String> tmp = Map.of("GIT_INDEX_FILE", tmpIndex.toString());
    Files.deleteIfExists(tmpIndex);
    Result head = git(null, "rev-parse", "-q", "--verify", "HEAD^{commit}");
    String parent = head.code() == 0 ? head.out().trim() : null;   // null: no commits yet
    if (parent != null) {
      Result rt = gitEnv(tmp, null, "read-tree", parent);
      if (rt.code() != 0) { log("git read-tree failed (will retry): " + rt.out().trim()); return; }
    }
    Result ui = gitEnv(tmp, files.toString(), "update-index", "--add", "--remove", "-z", "--stdin");
    if (ui.code() != 0) { log("git update-index failed (will retry): " + ui.out().trim()); return; }
    Result wt = gitEnv(tmp, null, "write-tree");
    if (wt.code() != 0) { log("git write-tree failed (will retry): " + wt.out().trim()); return; }
    String tree = wt.out().trim();
    if (note == null && parent != null && tree.equals(git(null, "rev-parse", parent + "^{tree}").out().trim())) {
      // Only differences are between index and work tree (e.g. user staged something); sync and stop.
      git(files.toString(), "update-index", "--add", "--remove", "-z", "--stdin");
      return;
    }

    // 3. Create the commit (no hooks, no signing) and move the branch, only if HEAD hasn't moved.
    String msg = "auto-commit " + LocalDateTime.now().withNano(0) + (note == null ? "" : " - " + note);
    List<String> ct = new ArrayList<>();
    if (useFallbackIdentity) {
      ct.addAll(List.of("-c", "user.name=auto-commit", "-c", "user.email=auto-commit@localhost"));
    }
    ct.addAll(List.of("commit-tree", tree, "-m", msg));
    if (parent != null) ct.addAll(List.of("-p", parent));
    Result c = git(null, ct.toArray(new String[0]));
    if (c.code() != 0) { log("commit failed (will retry): " + c.out().trim()); return; }
    String commit = c.out().trim();

    List<String> ur = new ArrayList<>(List.of("update-ref", "-m", msg, "HEAD", commit));
    ur.add(parent != null ? parent : "0000000000000000000000000000000000000000");
    Result u = git(null, ur.toArray(new String[0]));
    if (u.code() != 0) { log("update-ref failed (will retry): " + u.out().trim()); return; }

    // 4. Bring the real index in line for those files only; anything else the user staged stays staged.
    Result sync = git(files.toString(), "update-index", "--add", "--remove", "-z", "--stdin");
    if (sync.code() != 0) log("warning: index not updated: " + sync.out().trim());
    log("committed: " + msg);
  }

  public static void main(String[] args) throws Exception {
    int min = args.length >= 2 ? Integer.parseInt(args[0]) : 10;
    int max = args.length >= 2 ? Integer.parseInt(args[1]) : 20;
    if (min < 1 || max < min) {
      System.err.println("Usage: java AutoCommit.java [minSeconds maxSeconds]");
      System.exit(2);
    }
    if (!new File(".git").exists()) {
      System.err.println("Run this from the root of a Git repository (no .git here).");
      System.exit(1);
    }
    try {
      if (git(null, "--version").code() != 0) throw new RuntimeException();
    } catch (Exception e) {
      System.err.println("git was not found on the PATH.");
      System.exit(1);
    }

    // Private index lives inside the git directory (works for worktrees, where .git is a file).
    Path tmpIndex = Path.of(git(null, "rev-parse", "--git-path", "autocommit.index").out().trim())
              .toAbsolutePath();

    // If no git identity is configured, commits would fail: use a placeholder identity instead.
    boolean fallback = git(null, "config", "user.name").out().isBlank()
            || git(null, "config", "user.email").out().isBlank();

    // On Ctrl+C (or SIGTERM / closing the console window) make one final commit, then clean up.
    // The lock makes the hook wait for a cycle already in progress instead of racing it.
    // Not run on a hard kill (kill -9, Task Manager "End task", some IDE stop buttons).
    // Record which signal stopped us, then exit normally so the shutdown hook runs.
    // Shutdown hooks aren't told the cause, hence these handlers. On Windows, Ctrl+C maps to INT
    // and closing the console / logoff / shutdown to TERM; HUP doesn't exist there and is skipped. 
    String[][] signals = {
      { "INT",  "SIGINT (Ctrl+C)" },
      { "TERM", "SIGTERM (kill, or console closed)" },
      { "HUP",  "SIGHUP (terminal closed)" } };
    for (String[] s : signals) {
      String why = s[1];
      try {
        sun.misc.Signal.handle(new sun.misc.Signal(s[0]), sig -> {
          exitReason = why;
          System.exit(128 + sig.getNumber());
        });
      } catch (IllegalArgumentException notOnThisPlatform) { }
    }

    Object lock = new Object();
    Runtime.getRuntime().addShutdownHook(new Thread(() -> {
      synchronized (lock) {
        stopping = true;
        try {
          commitOnce(fallback, tmpIndex, "final commit, exiting on " + exitReason);
        } catch (Exception e) {
          log("final commit failed: " + e);
        }
        try { Files.deleteIfExists(tmpIndex); } catch (Exception ignored) { }
        log("stopped: " + exitReason);
      }
    }));

    log("Auto-committing " + String.join(" ", PATTERNS) + " every " + min + "-" + max + " s in "
      + new File("").getAbsolutePath() + " (Ctrl+C to stop)");
    Random rnd = new Random();
    while (true) {
      synchronized (lock) {
        if (stopping) return;
        try {
          commitOnce(fallback, tmpIndex, null);
        } catch (Exception e) {
          log("error (will retry): " + e);
        }
      }
      Thread.sleep(1000L * (min + rnd.nextInt(max - min + 1)));
    }
  }
}