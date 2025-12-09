"""
사칙연산 계산기 프로그램
작성자: 정화수
리뷰어: 김현철, 이창민, 김명훈, 김대경
"""

def add(a, b):
    """덧셈 함수"""
    return a + b

def subtract(a, b):
    """뺄셈 함수"""
    return a - b

def multiply(a, b):
    """곱셈 함수"""
    return a * b

def divide(a, b):
    """나눗셈 함수"""
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다!")
    return a / b

def calculator():
    """메인 계산기 함수"""
    print("=" * 40)
    print("사칙연산 계산기")
    print("=" * 40)
    
    while True:
        try:
            # 첫 번째 숫자 입력
            num1 = float(input("\n첫 번째 숫자를 입력하세요: "))
            
            # 연산자 입력
            print("\n연산자를 선택하세요:")
            print("+ : 덧셈")
            print("- : 뺄셈")
            print("* : 곱셈")
            print("/ : 나눗셈")
            operator = input("연산자: ").strip()
            
            # 두 번째 숫자 입력
            num2 = float(input("두 번째 숫자를 입력하세요: "))
            
            # 연산 수행
            if operator == '+':
                result = add(num1, num2)
                print(f"\n결과: {num1} + {num2} = {result}")
            elif operator == '-':
                result = subtract(num1, num2)
                print(f"\n결과: {num1} - {num2} = {result}")
            elif operator == '*':
                result = multiply(num1, num2)
                print(f"\n결과: {num1} * {num2} = {result}")
            elif operator == '/':
                result = divide(num1, num2)
                print(f"\n결과: {num1} / {num2} = {result}")
            else:
                print("잘못된 연산자입니다. +, -, *, / 중 하나를 입력하세요.")
                continue
            
            # 계속 계산할지 물어보기
            continue_calc = input("\n계속 계산하시겠습니까? (y/n): ").strip().lower()
            if continue_calc != 'y':
                print("계산기를 종료합니다.")
                break
                
        except ValueError as e:
            print(f"오류: {e}")
            print("올바른 숫자를 입력해주세요.")
        except Exception as e:
            print(f"오류가 발생했습니다: {e}")

if __name__ == "__main__":
    calculator()

