import os
import random
import discord
from discord import app_commands


# =========================
# إعداد البوت
# =========================

class HigirumaGames(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()


client = HigirumaGames()


# =========================
# /dice - رمي النرد
# =========================

@client.tree.command(name="dice", description="ارمي النرد 🎲")
async def dice(interaction: discord.Interaction):
    number = random.randint(1, 6)

    await interaction.response.send_message(
        f"🎲 {interaction.user.mention} رميت النرد وطلعت لك: **{number}**"
    )


# =========================
# /coin - قلب العملة
# =========================

@client.tree.command(name="coin", description="اقلب العملة 🪙")
async def coin(interaction: discord.Interaction):
    result = random.choice(["وجه 🪙", "كتابة 🪙"])

    await interaction.response.send_message(
        f"🪙 النتيجة: **{result}**"
    )


# =========================
# /random - رقم عشوائي
# =========================

@client.tree.command(name="random", description="اختر رقمًا عشوائيًا")
@app_commands.describe(
    minimum="أقل رقم",
    maximum="أكبر رقم"
)
async def random_number(
    interaction: discord.Interaction,
    minimum: int,
    maximum: int
):
    if minimum > maximum:
        await interaction.response.send_message(
            "❌ الرقم الأول يجب أن يكون أصغر من الرقم الثاني."
        )
        return

    number = random.randint(minimum, maximum)

    await interaction.response.send_message(
        f"🎯 الرقم العشوائي هو: **{number}**"
    )


# =========================
# /rps - حجر ورق مقص
# =========================

@client.tree.command(name="rps", description="العب حجر ورق مقص ✊")
@app_commands.describe(choice="اختر حجر أو ورق أو مقص")
@app_commands.choices(
    choice=[
        app_commands.Choice(name="حجر ✊", value="rock"),
        app_commands.Choice(name="ورق 📄", value="paper"),
        app_commands.Choice(name="مقص ✂️", value="scissors")
    ]
)
async def rps(
    interaction: discord.Interaction,
    choice: app_commands.Choice[str]
):
    bot_choice = random.choice(
        ["rock", "paper", "scissors"]
    )

    names = {
        "rock": "حجر ✊",
        "paper": "ورق 📄",
        "scissors": "مقص ✂️"
    }

    if choice.value == bot_choice:
        result = "🤝 تعادل!"

    elif (
        (choice.value == "rock" and bot_choice == "scissors") or
        (choice.value == "paper" and bot_choice == "rock") or
        (choice.value == "scissors" and bot_choice == "paper")
    ):
        result = "🏆 أنت الفائز!"

    else:
        result = "😢 أنا فزت عليك!"

    await interaction.response.send_message(
        f"👤 اختيارك: **{names[choice.value]}**\n"
        f"🤖 اختياري: **{names[bot_choice]}**\n\n"
        f"{result}"
    )


# =========================
# /guess - تخمين الرقم
# =========================

@client.tree.command(name="guess", description="خمن رقمًا من 1 إلى 10 🔢")
@app_commands.describe(number="اختر رقمًا من 1 إلى 10")
async def guess(
    interaction: discord.Interaction,
    number: int
):
    if number < 1 or number > 10:
        await interaction.response.send_message(
            "❌ اختر رقمًا من 1 إلى 10 فقط."
        )
        return

    correct_number = random.randint(1, 10)

    if number == correct_number:
        result = "🎉 ممتاز! لقد خمنت الرقم الصحيح!"
    else:
        result = (
            f"❌ لم توفق! الرقم الصحيح كان "
            f"**{correct_number}**."
        )

    await interaction.response.send_message(result)


# =========================
# /8ball - الكرة السحرية
# =========================

@client.tree.command(name="8ball", description="اسأل الكرة السحرية 🔮")
@app_commands.describe(question="اكتب سؤالك")
async def eight_ball(
    interaction: discord.Interaction,
    question: str
):
    answers = [
        "نعم، بالتأكيد! ✅",
        "لا ❌",
        "ربما 🤔",
        "بالتأكيد! 🔥",
        "لا أعتقد ذلك 😅",
        "اسألني لاحقًا 🔮",
        "الإجابة تبدو جيدة! 😎",
        "مستحيل! 😂",
        "الأمر يعتمد عليك 🤷",
        "نعم، بنسبة كبيرة! ⭐"
    ]

    answer = random.choice(answers)

    await interaction.response.send_message(
        f"🔮 سؤالك: **{question}**\n"
        f"✨ الإجابة: **{answer}**"
    )


# =========================
# /quiz - مسابقة معلومات عامة
# =========================

@client.tree.command(name="quiz", description="اختبر معلوماتك 🧠")
async def quiz(interaction: discord.Interaction):

    questions = [

        # علوم
        ("ما أكبر كوكب في المجموعة الشمسية؟", "المشتري"),
        ("ما الكوكب المعروف بالكوكب الأحمر؟", "المريخ"),
        ("ما الغاز الذي يحتاجه الإنسان للتنفس؟", "الأكسجين"),
        ("كم عدد عظام جسم الإنسان تقريبًا؟", "206"),
        ("ما أقرب نجم إلى الأرض؟", "الشمس"),
        ("ما الحيوان الذي يُعرف بسفينة الصحراء؟", "الجمل"),
        ("ما أسرع حيوان بري؟", "الفهد"),
        ("ما أكبر حيوان على الأرض؟", "الحوت الأزرق"),

        # جغرافيا
        ("ما عاصمة مصر؟", "القاهرة"),
        ("ما عاصمة فرنسا؟", "باريس"),
        ("ما عاصمة اليابان؟", "طوكيو"),
        ("ما أكبر قارة في العالم؟", "آسيا"),
        ("ما أكبر محيط في العالم؟", "المحيط الهادئ"),
        ("في أي قارة تقع مصر؟", "أفريقيا"),
        ("ما الدولة المعروفة بأرض الأهرامات؟", "مصر"),
        ("ما عاصمة المملكة العربية السعودية؟", "الرياض"),

        # تاريخ
        ("من بنى الأهرامات؟", "المصريون القدماء"),
        ("أين يقع تمثال أبو الهول؟", "الجيزة"),
        ("من كان يُحكم مصر في العصور القديمة؟", "الفراعنة"),
        ("ما اسم الحضارة القديمة التي قامت على نهر النيل؟", "الحضارة المصرية"),

        # رياضة
        ("كم عدد لاعبي فريق كرة القدم داخل الملعب؟", "11"),
        ("ما الرياضة التي تُلعب بالمضرب والكرة الصفراء؟", "التنس"),
        ("كم عدد الحلقات في شعار الألعاب الأولمبية؟", "5"),
        ("ما الرياضة التي يستخدم فيها اللاعب القفازات والحلبة؟", "الملاكمة"),

        # معلومات عامة
        ("كم عدد أيام الأسبوع؟", "7"),
        ("كم عدد أشهر السنة؟", "12"),
        ("كم عدد ألوان قوس قزح؟", "7"),
        ("ما لون الموز عندما ينضج غالبًا؟", "أصفر"),
        ("ما اللغة الأكثر تحدثًا من حيث عدد المتحدثين الأصليين؟", "الصينية"),
        ("ما اسم الكوكب الذي نعيش عليه؟", "الأرض"),

        # حيوانات
        ("ما أكبر حيوان بري؟", "الفيل"),
        ("ما الحيوان الذي يُعرف بملك الغابة؟", "الأسد"),
        ("ما الحيوان الذي يعيش في القطب الشمالي؟", "الدب القطبي"),
        ("ما الطائر الذي لا يستطيع الطيران ويعيش في القارة القطبية؟", "البطريق"),

        # رياضيات
        ("كم يساوي 5 + 5؟", "10"),
        ("كم يساوي 10 × 10؟", "100"),
        ("كم يساوي 100 ÷ 10؟", "10"),
        ("كم عدد أضلاع المثلث؟", "3"),
        ("كم عدد أضلاع المربع؟", "4"),

        # تقنية
        ("ماذا يعني CPU؟", "وحدة المعالجة المركزية"),
        ("ماذا يعني AI؟", "الذكاء الاصطناعي"),
        ("ما الجهاز الذي نستخدمه للاتصال بالإنترنت لاسلكيًا؟", "الراوتر"),

        # فضاء
        ("ما اسم مجرتنا؟", "درب التبانة"),
        ("ما النجم الموجود في مركز مجموعتنا الشمسية؟", "الشمس"),
        ("ما القمر الطبيعي للأرض؟", "القمر"),

    ]

    question, answer = random.choice(questions)

    await interaction.response.send_message(
        f"🧠 **سؤال المسابقة:**\n\n"
        f"❓ {question}\n\n"
        f"💡 الإجابة الصحيحة: ||{answer}||"
    )


# =========================
# /slots - ماكينة الحظ
# =========================

@client.tree.command(name="slots", description="العب ماكينة الحظ 🎰")
async def slots(interaction: discord.Interaction):

    symbols = [
        "🍒",
        "🍋",
        "⭐",
        "💎",
        "7️⃣"
    ]

    a = random.choice(symbols)
    b = random.choice(symbols)
    c = random.choice(symbols)

    if a == b == c:
        result = "🎉 جاكبوت! فوز كبير!"

    elif a == b or b == c or a == c:
        result = "😎 فوز صغير!"

    else:
        result = "😢 حظ أوفر المرة القادمة!"

    await interaction.response.send_message(
        f"🎰 | {a} | {b} | {c} |\n\n"
        f"{result}"
    )


# =========================
# /profile - الملف الشخصي
# =========================

@client.tree.command(name="profile", description="اعرض ملفك الشخصي 👤")
async def profile(interaction: discord.Interaction):

    await interaction.response.send_message(
        f"👤 **ملف اللاعب**\n\n"
        f"الاسم: {interaction.user.mention}\n"
        f"🎮 المستوى: 1\n"
        f"🏆 النقاط: 0\n"
        f"⭐ الخبرة: 0"
    )


# =========================
# /leaderboard - المتصدرين
# =========================

@client.tree.command(
    name="leaderboard",
    description="عرض قائمة المتصدرين 🏆"
)
async def leaderboard(
    interaction: discord.Interaction
):

    await interaction.response.send_message(
        "🏆 **قائمة المتصدرين**\n\n"
        "🥇 المركز الأول — قريبًا\n"
        "🥈 المركز الثاني — قريبًا\n"
        "🥉 المركز الثالث — قريبًا"
    )


# =========================
# تشغيل البوت
# =========================

TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    raise ValueError(
        "لم يتم العثور على DISCORD_TOKEN"
    )

client.run(TOKEN)
