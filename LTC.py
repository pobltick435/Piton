nums = [4 , 8 ,19 ,5]
target = 24

def ind_trgt(ls , trgt):
    for num in ls:
        for adr in ls:
            mach = num + adr
            if mach == trgt:
                lsmtd = [ls.index(num) , ls.index(adr)]
                print(lsmtd)
                


ind_trgt(nums, target)