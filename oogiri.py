# お題のリスト（自分で増やしてOK）
OGIRI_PROMPTS = [
    "こんなマイクラの実績は嫌だ。どんな実績？",
    "クリーパーの意外な悩みとは？",
    "エンダードラゴンが実は○○だった！？",
    "「村人が急に話し始めた！」最初に言った一言とは？",
    "マイクラの世界に〇〇が導入されたらどうなる？",
    "水バケツ着地しようとしたら水が消えた、なぜ消えた?",
]

@bot.slash_command(name="大喜利", description="大喜利のお題を出します")
async def ogiri(ctx):
    prompt = random.choice(OGIRI_PROMPTS)
    await ctx.respond(f"🗯️ **お題：** {prompt}")
