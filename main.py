from playwright.sync_api import sync_playwright, Playwright, Browser, BrowserContext, Locator, Page
from time import sleep
import random

# 反爬函数
def human_click(locator: Locator):
    """带随机延迟的点击，模拟真人思考和操作"""
    # 点击前的“瞄准”时间
    sleep(random.uniform(0.3, 0.8))
    # 执行点击 (增加按压延迟)
    locator.click(delay=random.randint(100, 300))
    # 点击后的“反应”时间
    sleep(random.uniform(1.0, 2.0))

# 反爬函数
def random_sleep(a=1, b=3):
    """随机 sleep 时间，范围 [a, b]"""
    print(f"random sleep: {random.uniform(a, b)}")
    sleep(random.uniform(a, b))

def open_page(context: BrowserContext, url: str):
    page = context.new_page()
    try:
        random_sleep()
        page.goto(url, wait_until="commit") # 先等 commit
        page.bring_to_front()
        # 分段等待
        page.wait_for_load_state("domcontentloaded", timeout=20_000)
        print(f"page domcontentloaded: {page.title()}")
        try:
            page.wait_for_load_state("networkidle", timeout=5_000) # 给 5 秒即可，不用太长
            print(f"page networkidle: {page.title()}")
        except:
            pass
        return page
    except Exception as e:
        page.close()
        if i == retries:
            print(f"最终加载失败: {e}")
            raise e
        print(f"连接失败，正在进行第 {i+1} 次重试...")
        sleep(2) # 等待一下再重试

def auto_chrome():
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp('http://127.0.0.1:9222')
        context = browser.contexts[0] if browser.contexts else browser.new_context()

        page = open_page(context, "https://www.baidu.com")

        page.set_default_timeout(30_000)
        page.set_default_navigation_timeout(30_000)
        page.bring_to_front()

        search_input = page.locator("#chat-textarea")
        search_input.first.fill("AI新闻")

        search_btn = page.locator("button").filter(has_text="百度一下")
        human_click(search_btn)

if __name__ == '__main__':
    auto_chrome()