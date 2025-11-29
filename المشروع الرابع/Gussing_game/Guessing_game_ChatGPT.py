## can you write me a python guessing game where 
# - start the game greeting the player,
# - player should pick a number between 1and 10,
# -pc shouhd pick a random number  between1 and 10, 
# if player choose the same as pc, we should  print something nice to him, 
# if not we should start giving the player some hints,we should record number attempts,
#  we should show the min number of attempts to user, 
#  if the game is done we should ask the user if they to play again
# تطوير اللعبة
# عرض مستوى اللاعب حسب عدد المحاولات 
#  "اتاحة خيار"تلعب تاني بعد نهاية كل جولة
import random  # استيراد مكتبة random لاستخدام الأرقام العشوائية

def guessing_game():
    min_attempts = None  # لتخزين أقل عدد من المحاولات التي قام بها اللاعب

    while True:
        print("Welcome to the guessing game!")  # ترحيب باللاعب
        print("Pick a number between 1 and 10.")  # توجيه بسيط للاعب

        pc_number = random.randint(1, 10)  # اختيار رقم عشوائي من 1 إلى 10 بواسطة الكمبيوتر
        attempts = 0  # عداد المحاولات يبدأ من صفر

        while True:
            try:
                guess = int(input("Enter your guess: "))  # إدخال الرقم من المستخدم وتحويله إلى عدد صحيح
                if guess < 1 or guess > 10:
                    print("Please pick a number between 1 and 10.")
                    continue  # إعادة المحاولة إذا كان الرقم خارج النطاق
            except ValueError:
                print("That's not a valid number.")  # في حالة كتابة شيء غير رقمي
                continue

            attempts += 1  # زيادة عدد المحاولات بعد كل محاولة

            if guess == pc_number:
                print(f"Great job! You guessed it right: {pc_number} 🎉")
                print(f"You took {attempts} attempts.")
                if min_attempts is None or attempts < min_attempts:
                    min_attempts = attempts  # تحديث أقل عدد من المحاولات
                    print("👏 New record! That's the fewest attempts so far.")
                else:
                    print(f"The best record so far is {min_attempts} attempts.")
                break  # كسر الحلقة الداخلية بعد التخمين الصحيح
            else:
                if guess < pc_number:
                    print("Try a higher number.")  # تلميح: الرقم المطلوب أكبر
                else:
                    print("Try a lower number.")  # تلميح: الرقم المطلوب أصغر

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("Thanks for playing! Goodbye!")  # رسالة وداع عند الخروج
            break  # إنهاء اللعبة
# # 1. import random

# شرح: هنا بنستورد مكتبة random التي تُستخدم لاختيار الأرقام العشوائية في اللعبة.

# 2. def guessing_game():
# شرح: نُعرّف دالة guessing_game() التي تحتوي على اللعبة نفسها.

# 3. min_attempts = None
# شرح: هنا بنعرف متغير اسمه min_attempts لتخزين أقل عدد من المحاولات التي قام بها اللاعب.

# 4. while True:
# شرح: هنا بنبدأ حلقة لانهائية (True) بحيث تبقى اللعبة مستمرة حتى يقرر اللاعب التوقف.
# 5. print("Welcome to the guessing game!")
# شرح: يتم طباعة رسالة ترحيب باللاعب.
# 6. print("Pick a number between 1 and 10.")
# شرح: يتم عرض تعليمات لللاعب ليختار رقمًا بين 1 و 10.
# 7. pc_number = random.randint(1, 10)
# شرح: الكمبيوتر يختار رقمًا عشوائيًا بين 1 و 10.
# 8. attempts = 0
# شرح: المتغير attempts يبدأ من صفر، ويعد المحاولات التي يقوم بها اللاعب.
# 9. while True:
# شرح: تبدأ حلقة داخلية لاستقبال المدخلات من اللاعب والتفاعل معها.
# 10. try:
# شرح: نستخدم try لالتقاط أي خطأ قد يحدث أثناء محاولة تحويل المدخلات إلى عدد صحيح.
# 11. guess = int(input("Enter your guess: "))
# شرح: يتم طلب الإدخال من اللاعب وتحويله إلى عدد صحيح باستخدام int().
# 12. if guess < 1 or guess > 10:
# شرح: إذا كان الرقم المدخل خارج النطاق (أقل من 1 أو أكبر من 10)، يتم عرض رسالة تطلب من اللاعب اختيار رقم ضمن هذا النطاق.
# 13. continue

# شرح: إذا كان الرقم المدخل غير صحيح، يعود البرنامج إلى البداية ويطلب من اللاعب إعادة المحاولة.
# 14. except ValueError:



# شرح: إذا أدخل اللاعب شيئًا غير رقمي، يتم التقاط الخطأ وطباعة رسالة تطلب منه إدخال رقم صالح.


# 15. attempts += 1



# شرح: بعد كل محاولة، يتم زيادة عدد المحاولات بمقدار 1.


# 16. if guess == pc_number:



# شرح: إذا كانت إجابة اللاعب صحيحة (أي تخمينه يساوي الرقم السري)، يتم عرض رسالة تهنئة.


# 17. print(f"You took {attempts} attempts.")



# شرح: يتم عرض عدد المحاولات التي استغرقها اللاعب لتخمين الرقم بشكل صحيح.


# 18. if min_attempts is None or attempts < min_attempts:



# شرح: إذا كانت هذه هي المرة الأولى التي يلعب فيها اللاعب أو إذا كان قد سجل أقل عدد من المحاولات، يتم تحديث الرقم القياسي.


# 19. print("👏 New record! That's the fewest attempts so far.")



# شرح: إذا كانت هذه هي أقل عدد من المحاولات، يتم عرض رسالة تقول أن اللاعب سجل رقمًا قياسيًا جديدًا.


# 20. else:



# شرح: إذا لم يكن اللاعب قد سجل رقمًا قياسيًا، يتم عرض أفضل سجل تم تحقيقه سابقًا.


# 21. break



# شرح: بعد أن يخمن اللاعب الرقم بشكل صحيح، نخرج من الحلقة الداخلية.


# 22. else:



# شرح: إذا لم يكن التخمين صحيحًا، نعرض تلميحًا للاعب. إذا كان الرقم المدخل أصغر من الرقم السري، نقول له "حاول رقمًا أكبر". إذا كان أكبر، نقول له "حاول رقمًا أصغر".


# 23. play_again = input("Do you want to play again? (yes/no): ").strip().lower()



# شرح: يتم سؤال اللاعب إذا كان يريد اللعب مرة أخرى. تتم معالجة المدخل ليكون إجابة بـ "نعم" أو "لا".


# 24. if play_again != "yes":



# شرح: إذا كانت إجابة اللاعب لا تحتوي على "نعم"، ننهي اللعبة.


# 25. print("Thanks for playing! Goodbye!")



# شرح: إذا قرر اللاعب إنهاء اللعبة، نقول له "شكرًا للعب، وداعًا!".


# 26. break



# شرح: نخرج من الحلقة الرئيسية لانهائية، وبالتالي تنتهي اللعبة.