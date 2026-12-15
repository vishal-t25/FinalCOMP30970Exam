num_commands = int(input())

class Teque:
    def __init__(self, next = None, prev = None, val = None):
        self.next = None
        self.prev = None
        self.val = None




head = Teque()

tail = head

mid = head


size = 0

for _ in range(num_commands):
    command, v = input().split()
    v = int(v)

    match command:
        case "push_back":
            if tail.val:
                new = Teque(prev = tail, val = v)
                tail.next = new
                tail = new
            else:
                tail.val = v

            size+=1
            if mid.next and (size +1) % 2 == 1:
                mid = mid.next
        case "push_front":
            if head.val:
                new = Teque(next = head, val = v)
                head.prev = new
                head = new
            else:
                head.val = v
            size+=1
            if mid and mid.next and (size +1) % 2 == 1:
                mid = mid.next
            
        case "push_middle":
            if mid.val:
                new = Teque(next = mid.next, prev = mid, val = v)
                mid.next = new
                mid = new
            else:
                mid.val = v
            size+=1
            if mid.next and (size +1) % 2 == 1:
                mid = mid.next

        case "get":
            i = v
            curr = head
            while i > 0:
                print(curr.val)
                curr = curr.next
                i -= 1
            print(curr.val)

        


