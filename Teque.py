num_commands = int(input())

class Teque:
    def __init__(self, next = None, prev = None, val = None):
        self.next = None
        self.prev = None
        self.val = None




head = None

tail = head

mid = head


size = 0

for _ in range(num_commands):
    command, v = input().split()
    v = int(v)

    match command:
        case "push_back":
            if tail:
                new = Teque(prev = tail, val = v)
                tail.next = new
            else:
                tail = Teque(val = v)

            size+=1
            if mid.next and (size +1) % 2 == 1:
                mid = mid.next
        case "push_front":
            if head:
                new = Teque(next = head, val = v)
                head.prev = new
            else:
                head = Teque(val = v)
            size+=1
            if mid and mid.next and (size +1) % 2 == 1:
                mid = mid.next
            
        case "push_middle":
            if mid:
                new = Teque(next = mid.next, prev = mid, val = v)
                mid.next = new
                mid = new
            else:
                mid = Teque(val=v)
            size+=1
            if mid.next and (size +1) % 2 == 1:
                mid = mid.next

        case "get":
            i = v
            curr = head
            while i > 0:
                curr = curr.next

            print(curr.val)

        


