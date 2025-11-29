# بنستخدمها علشان نختار رقم عشوائي
import random
# الدالة بتعرض رسائل للمستخدم على الشاشة
print("Hi, welcome to  the player of the number guessing game")
# هنا بنرحب بالمستخدم وبنقوله ازاي يلعب اللعبة (انه هيخمن رقم ما بين 1 و10)
print("I chose a random number between 1and 10, Guess the number")
# دالة بتختار رقم عشوائي بين الرقمين 1و 10
#  هو المتغير الذي هيخزن الرقم السر يالل ي الكمبيوتر اختارهsecret_number
secret_number = random.randint(1, 10)
# بنحدد عدد المحاولات اللي يقدر المستخدم يختبر فيها حظه وعند 10 محاولات علشان يخمن الرقم
attempts = 5

# بنبدأ حلقة تكرار هتستمر لحد ما يخلصوا المحاولات, طالما فيه محاولات هيستمر المستخدم في التخمين
while attempts > 0:
# بنحول المدخلات من نوع رقم صحيح الى نص
# guess هو المتغير الذي هيخزن الرقم اللي دخلته انت
    guess = int(input("write number between 1 and 10:  ")) 
# هنا بنقارن بين الرقم اللي دخله المستخدم guess والرقم الذي اختاره الكمبيوتر secret_number
    if guess > secret_number :
        print("It's lower! ") # اذا كان أكبر من الرقم السر نعرض يان الرقم السر ي أقل  من كده
    elif guess < secret_number :
        print("It's higher! ")        # اذا كان أقل من الرقم السر نعرض يانه الرقم السر ي أكبر  من كده
# اذا كانت الاجابة صحيحة نعرض له "مبروك خمنت الرقم الصح وتخرج من الحلقة باستخدام break"
    else:
        print( f"congratulations! The number is correct {secret_number} ")
        break
# عملية لطرح واحد من العدد الحالي للمحاولات يعني اذا كان عندك 5 محاولات وكتبت رقم غلط هينقص المحاولا ت المتاحة 
attempts -=1
# هنا نعرض للمسخدم عدد المحاولات المتبقية باستخدامf string
print(f"you have {attempts} attempts left ")
# دا شرط بيشوف اذا كانت المحاولات خلصت 
# لو المحاولات خلصت بدون ما يخمن الرقم الصح بنعرض له رسالة
if attempts == 0:
    print(f"sorry, The attempts have been completed, The numbers was:{secret_number}  =")

