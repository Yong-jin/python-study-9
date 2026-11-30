# 문제4) 좌석 예약 [2차원 리스트, while, 조건문]
# 3행 5열 좌석을 모두 'O'(빈 좌석)로 만드세요.
# '행 열' 을 입력 받아 예약하고 'X' 로 바꾸세요. 'q' 를 입력하면 종료합니다.
# - 이미 예약된 좌석이면 '이미 예약된 좌석입니다'
# - 범위를 벗어나면 '없는 좌석입니다'
# 종료할 때 좌석표와 남은 좌석 수를 출력하세요.

# 입력 예) 1 2 → 1행 2열 예약 완료
# 입력 예) 1 2 → 이미 예약된 좌석입니다
# 입력 예) 4 1 → 없는 좌석입니다
# 입력 예) 3 5 → 3행 5열 예약 완료
# 입력 예) q
# 출력 예)
# 1행: O X O O O
# 2행: O O O O O
# 3행: O O O O X
# 남은 좌석: 13




empty_seat = 'O'
reserved_seat = 'X'
seats = []
for i in range(3):
    seats.append( [empty_seat]*5 )


# print(f'')
# for i in range(len(seats)):
#     print(f'{i+1}행: ', end="")
#     for j in range(len(seats[i])):
#         print(f'{seats[i][j]:>3}', end="")
#     print()

total_seats = len(seats)*len(seats[0])
seat_count = 0


while True:
    inp = input('좌석입력(q입력시 종료):').split()

    if inp[0] == 'q':
        print(f'{'':6}{"1열":>3}{"2열":>3}{"3열":>3}{"4열":>3}{"5열":>3}')
        for i in range(len(seats)):
            print(f'{i+1}행: ', end="")
            for j in range(len(seats[i])):
                print(f'{seats[i][j]:>4}', end="")
            print()
        print(f'잔여좌석 : {total_seats - seat_count}')
        break

    row = int(inp[0])
    col = int(inp[1])

    #row < 1 or row > 3
    if not ((1<=row<=3) and (1<=col<=5)):
        print("없는 좌석입니다.")
        continue

    #예약시도  그 자리값 'O' 'X'

    if seats[row-1][col-1] == reserved_seat:
        print("이미 예약된 좌석입니다.")
        continue

    # 진짜 예약 가능한 상태
    #seats[row-1][col-1] = 'X'
    seats[row-1][col-1] = reserved_seat
    print(f'{row}행 {col}열 예약 완료')    
    seat_count += 1 


'''

좌석정보 리스트 생성   3*5   O X  
반복문
    q 입력종료

    입력 정상범위?

    if 자리 없으면 예약
    자리 있으면 불가

    전체좌석 : 저장
    현재예약 : count++

    전체 좌석 - 현재예약좌석 

'''