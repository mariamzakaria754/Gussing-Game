import random  # استيراد مكتبة random لاستخدامها لاختيار رقم عشوائي

def guessing_game():  # تعريف الدالة الخاصة بلعبة التخمين
    min_attempts = float('inf')  # تعيين قيمة البداية لعدد المحاولات إلى "اللانهاية"، وهي قيمة أكبر من أي عدد ممكن
    
    while True:  # بداية حلقة لا نهائية لتمكين اللعبة من التكرار عدة مرات
        print("\n🧠 Welcome to the Guessing Game!")  # طباعة رسالة ترحيب للمستخدم
        
        pc_number = random.randint(1, 10)  # الكمبيوتر يختار رقم عشوائي بين 1 و 10
        guesses = []  # إنشاء قائمة لتخزين المحاولات السابقة
        
        while True:  # بداية حلقة فرعية لتكرار التخمينات حتى يكتشف المستخدم الرقم الصحيح
            try:
                guess = int(input("Guess a number between 1 and 10: "))  # يطلب من المستخدم تخمين الرقم وتحويله إلى عدد صحيح
                if guess < 1 or guess > 10:  # إذا كان التخمين خارج النطاق المحدد
                    print("Out of range! Try between 1 and 10.")  # إعلام المستخدم بأنه خارج النطاق
                    continue  # العودة إلى بداية الحلقة للطلب من المستخدم تخمين آخر
            except ValueError:  # إذا أدخل المستخدم قيمة غير رقمية
                print("Invalid input. Please enter a number.")  # إعلام المستخدم أن الإدخال غير صالح
                continue  # العودة إلى بداية الحلقة للطلب من المستخدم إدخال قيمة صحيحة
            
            guesses.append(guess)  # إضافة التخمين إلى قائمة المحاولات السابقة
            
            if guess == pc_number:  # إذا كان التخمين صحيحًا
                print(f"🎯 Well done! The correct number was {pc_number}")  # إعلام المستخدم بأنه نجح في التخمين
                print(f"Attempts: {len(guesses)}")  # طباعة عدد المحاولات التي استغرقها المستخدم
                print(f"Your guesses: {guesses}")  # طباعة قائمة المحاولات

                if len(guesses) < min_attempts:  # إذا كان عدد المحاولات الجديدة أقل من السجل السابق
                    min_attempts = len(guesses)  # تحديث السجل بأقل عدد محاولات
                    print("🔥 New record for fewest attempts!")  # إعلام المستخدم بتسجيل رقم قياسي جديد
                else:  # إذا لم يتم كسر السجل
                    print(f"🏅 Best record remains: {min_attempts} attempts.")  # طباعة السجل السابق
                
                break  # إنهاء الحلقة عندما يتم التخمين الصحيح
                
            elif guess < pc_number:  # إذا كان التخمين أقل من الرقم الصحيح
                print("Try a higher number.")  # إرشاد المستخدم لتخمين عدد أكبر
            else:  # إذا كان التخمين أكبر من الرقم الصحيح
                print("Try a lower number.")  # إرشاد المستخدم لتخمين عدد أصغر
        
        if input("Do you want to play again? (yes/no): ").strip().lower() != "yes":  # سؤال المستخدم إذا كان يريد لعب جولة جديدة
            print("Thanks for playing! See you next time 👋")  # إذا كانت الإجابة "لا"، طباعة رسالة شكر
            break  # إنهاء الحلقة الرئيسية والتوقف عن اللعبة

guessing_game()  # استدعاء الدالة لتشغيل اللعبة
