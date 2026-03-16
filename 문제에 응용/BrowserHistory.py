from platform import node



class ListNode(object):
    def __init__(self, val=0, next=None,prev=None):##wlinkedlist
        self.val = val
        self.next = next
        self.prev = prev
class BrowserHistory(object):
    def __init__(self,homepage):
        self.head = self.current = ListNode(val=homepage)
    def visit(self,url):
        self.current.next = ListNode(val=url,prev=self.current)
        self.current = self.current.next
        return None

    def back(self,steps):
        for _ in range(steps):
            if self.current.prev is None:
                break
            self.current = self.current.prev
        return self.current.val

    def forward(self,steps):
        for _ in range(steps):
            if self.current.next is None:
                break
            self.current = self.current.next
        return self.current.val


##노드가 아무도 참조 하지 않으면 메모리에서 지워버린다. 따로 지워줄 필요가 없음


browserhistory = BrowserHistory("https://galle-malle.com")
browserhistory.visit("https://www.google.com")
browserhistory.visit("facebook.com")
browserhistory.visit("youtube.com")
browserhistory.visit("instagram.com")
browserhistory.back(1)
browserhistory.back(2)
browserhistory.back(3)
browserhistory.forward(1)
browserhistory.visit("linkedin.com")
browserhistory.forward(2)
browserhistory.back(2)
browserhistory.back(7)


