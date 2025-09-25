from functions import yonkou

# def tenJudge(a,b,c,d):
#     if 10 in yonkou(a,b,c,d):
#         print("10を作ることができます")
#     else:
#         print("10を作ることはできません")

def can_make_10():
    numbers = (input("4桁の数を入力してください："))
    if len(numbers) == 4:
        a = int(numbers[0])
        b = int(numbers[1])
        c = int(numbers[2])
        d = int(numbers[3])
        if 10 in yonkou(a,b,c,d):
            print("10を作ることができます")
        else:
            print("10を作ることはできません")
    else :
        print("4桁の数を入力してください！")
    

can_make_10()
