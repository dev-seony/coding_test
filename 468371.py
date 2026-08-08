def solution(signals):
    
    length = len(signals)
    
    for sec in range(1, 100000):
        yellow_count = 0 
        
        # 배열 내 반복문의 경우 쪼개어 활용하기
        for g, y, r in signals:
            k = g + y + r  # 한 주기
            
            current = (sec - 1) % k + 1
            
            # [차이점]
            # 기존 풀이 -> 전부 세팅한 후 확인
            # 현재 풀이 -> 현재 시간에 노란불인지 검사하며 넘어감
            if g < current <= g + y:
                yellow_count += 1
        
        if yellow_count == length:
            return sec
            
    return -1
    
        
    '''
    [기존 풀이]
    문제점 -> 메모리 낭비
    
    a = [[x, 0] for x in range(1, 10000001)]
    length = len(signals)
    # print(a)

    # 반복문을 비효율적으로 설계함
    # signals의 원소들을 꺼내어 반복문을 설계했다면 더 깔끔한 코드가 나올 듯
    for i in range(length):
        start = signals[i][0]
        time = signals[i][1]
        for j in range(time):
            a[start + j][1] = a[start + j][1] + 1

        k = sum(signals[i])  # 간격
        start += k

        while (start + time) <= 10000000:
            for j in range(time):
                a[start + j][1] = a[start + j][1] + 1
            start += k

    flag = 0
    for i in a:
        if i[1] == length:
            print(i[0])
            answer = i[0]
            flag = 1
            break

    if flag == 0:
        answer = -1

    return answer
    '''
