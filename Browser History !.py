class BrowserHistory:
    def __init__(self, homepage):
        self.history = [homepage]
        self.current = 0

    def visit(self, url):
        self.history = self.history[:self.current + 1]
        self.history.append(url)
        self.current += 1

    def back(self, steps):
        self.current = max(0, self.current - steps)
        return self.history[self.current]

    def forward(self, steps):
        self.current = min(len(self.history) - 1, self.current + steps)
        return self.history[self.current]


#output !!

browser = BrowserHistory("google.com")

browser.visit("youtube.com")
browser.visit("leetcode.com")

print(browser.back(1))
print(browser.back(1))
print(browser.forward(1))
browser.visit("instagram.com")

print(browser.forward(2))
print(browser.back(2))
