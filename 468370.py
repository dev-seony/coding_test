def solution(message, spoiler_ranges):
    # 단어에 대한 정보 넣을 리스트. 
    # 문자열, 시작 인덱스, 끝 인덱스로 구성
    words_info = [] 
    
    curr = 0 # words_info에 넣을 인덱스 정보
    
    for word in message.split(' ') :
        start = curr
        end = curr + len(word) - 1
        words_info.append((word, start, end))
        curr += len(word) + 1
        
    print(words_info)
    spo = set()
    non_spo = set()
    
    for word, w_start, w_end in words_info :
        flag = 0
        
        # 스포일러 범위와 겹친다면 1
        for s_start, s_end in spoiler_ranges :
            
            # 단어와 스포일러 범위가 조금이라도 겹치는지 확인하는 방법
            if w_start <= s_end and w_end >= s_start :
                flag = 1
                break
        
        # 겹치지 않는다면
        if flag == 0 :
            non_spo.add(word)
        else :
            spo.add(word)
            
    print(spo)
    print(non_spo)
    result = len(spo - non_spo)
    return result
    