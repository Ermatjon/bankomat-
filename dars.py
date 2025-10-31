kupyuralar=[100000,50000,20000,10000,5000,2000,1000]
summ=int(input("Yechmoqchi bolgan summangizni kiriting:(ming sumda)"))
if summ % 1000 != 0 :
    print("Iltimos summani 1000 sumga karrali qilib kiriting:")
else:
    print("\nKupyuralar taqsimoti: ")
for kupyura in kupyuralar:
    son1=summ//kupyura
    if son1>0:
        print(f"{son1} ta {kupyura}sum")
    summ=summ%kupyura
if summ==0:
    print("\n Pul muvaffaqiytli taqsimlandi:")
