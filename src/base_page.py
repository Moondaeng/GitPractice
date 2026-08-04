class BasePage:
    """페이지 탐색에 필요한 공통 기능을 제공하는 기본 Page Object."""

    def __init__(self, sleep=300):
        self.sleep = 300


for i in range(1, 101):
    if i % 2 == 0 and i % 5 == 0:
        print(f"{i}: 2의 배수이자 5의 배수입니다")
    elif i % 2 == 0:
        print(f"{i}: 2의 배수입니다")
    elif i % 5 == 0:
        print(f"{i}: 5의 배수입니다")
    else:
        print(i)
