import datetime

# 1. 전공 데이터베이스 (Dictionary와 List 활용)
MAJOR_DB = {
    "데이터과학": [
        {"type": "도서", "name": "파이썬 데이터 분석 기초", "importance": 5, "difficulty": 2},
        {"type": "강의", "name": "머신러닝 알고리즘 실습", "importance": 4, "difficulty": 4},
        {"type": "도서", "name": "통계학의 이해", "importance": 5, "difficulty": 3}
    ],
    "컴퓨터공학": [
        {"type": "강의", "name": "자료구조와 알고리즘", "importance": 5, "difficulty": 4},
        {"type": "도서", "name": "운영체제론", "importance": 4, "difficulty": 5}
    ]
}

# 필수 과목 리스트
REQUIRED_COURSES = ["컴퓨터와프로그래밍1", "대학수학", "글쓰기기초"]


# 핵심 기능 1: 학점 및 졸업 관리 시스템
def manage_credits(current_credits, target_credits=130):
    remaining = target_credits - current_credits
    print("\n--- [1] 학점 및 졸업 관리 ---")
    if remaining > 0:
        print(f"현재 이수 학점: {current_credits}학점")
        print(f"졸업까지 남은 학점: {remaining}학점")
    else:
        print("졸업 이수 학점을 모두 채웠습니다.")
    
    # 임의의 이수 완료 과목 리스트
    completed_courses = ["대학수학"] 
    missing_courses = [course for course in REQUIRED_COURSES if course not in completed_courses]
    
    print("\n[미이수 필수 과목 리스트]")
    for idx, course in enumerate(missing_courses, 1):
        print(f"{idx}. {course}")


# 핵심 기능 2: 전공 맞춤형 도서 및 강의 추천 (표 형태 제공)
def recommend_major_resources(major_name):
    print(f"\n--- [2] {major_name} 전공 가이드 ---")
    
    if major_name in MAJOR_DB:
        resources = MAJOR_DB[major_name]
        # 중요도 내림차순, 난이도 오름차순으로 정렬 (람다 활용)
        sorted_resources = sorted(resources, key=lambda x: (-x['importance'], x['difficulty']))
        
        # 텍스트 표(Table) 출력
        print(f"{'분류':<5} | {'자료명':<20} | {'중요도':<5} | {'난이도':<5}")
        print("-" * 45)
        for res in sorted_resources:
            print(f"{res['type']:<5} | {res['name']:<20} | {res['importance']:<6} | {res['difficulty']:<5}")
    else:
        print("해당 전공 데이터가 존재하지 않습니다.")


# 핵심 기능 3: 과제 마감일 및 우선순위 정렬 시스템
def prioritize_assignments(assignments):
    print("\n--- [3] 과제 우선순위 가이드 ---")
    now = datetime.datetime.now()
    valid_assignments = []

    for task in assignments:
        deadline = task['deadline']
        time_left = (deadline - now).total_seconds() / 3600  # 남은 시간을 '시간' 단위로 환산
        
        if time_left > 0:
            # 우선순위 점수 = 소요 시간 / 남은 시간 (값이 클수록 급한 과제)
            task['priority_score'] = task['estimated_hours'] / time_left
            task['time_left_hours'] = time_left
            valid_assignments.append(task)

    # 우선순위 점수 기준 내림차순 정렬
    sorted_tasks = sorted(valid_assignments, key=lambda x: x['priority_score'], reverse=True)

    print(f"{'순위':<4} | {'과제명':<15} | {'남은 시간':<10} | {'예상 소요':<10}")
    print("-" * 50)
    for idx, task in enumerate(sorted_tasks, 1):
        print(f"{idx:<4} | {task['name']:<15} | {task['time_left_hours']:.1f}시간{'':<3} | {task['estimated_hours']}시간")


# 메인 실행부
def main():
    while True:
        print("\n=== 신입생 학업 가이드 시스템 ===")
        print("1. 학점 관리 및 필수 과목 확인")
        print("2. 전공별 도서/강의 가이드")
        print("3. 과제 우선순위 계산기")
        print("0. 프로그램 종료")
        
        choice = input("원하는 메뉴를 선택하세요: ")
        
        if choice == '1':
            try:
                current = int(input("현재 이수한 학점을 입력하세요: "))
                manage_credits(current)
            except ValueError:
                print("숫자만 입력해야 합니다.")
                
        elif choice == '2':
            major = input("전공을 입력하세요 (예: 데이터과학, 컴퓨터공학): ")
            recommend_major_resources(major)
            
        elif choice == '3':
            # 과제 데이터 더미 생성 (현재 시간 기준으로 마감일 설정)
            now = datetime.datetime.now()
            assignments = [
                {"name": "컴프 파이썬 과제", "deadline": now + datetime.timedelta(days=2), "estimated_hours": 10},
                {"name": "글쓰기기초 에세이", "deadline": now + datetime.timedelta(days=5), "estimated_hours": 5},
                {"name": "대학수학 문제풀이", "deadline": now + datetime.timedelta(days=1), "estimated_hours": 8}
            ]
            prioritize_assignments(assignments)
            
        elif choice == '0':
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 입력입니다. 다시 선택해주세요.")

if __name__ == "__main__":
    main()