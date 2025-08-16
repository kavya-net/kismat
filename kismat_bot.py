@bot.event
async def on_member_join(member):
    channel = bot.get_channel(1405960233917878402)  # replace with channel ID
    if channel is None:
        return

    embed = discord.Embed(
        title="✨ Welcome to 〢『𝙈𝙮𝙨𝙩𝙞𝙘 𝙍𝙚𝙖𝙡𝙢』 ✨",
        description=(
            f"👤 **{member.mention} just entered the realm...**\n"
            "Take a step forward, traveler—your journey begins now.\n\n"
            "📌 Make sure to:\n"
            "・Read the <#rules>\n"
            "・Claim your <#roles>\n"
            "・Join the <#general>\n\n"
            "⚔️ *Choose wisely, speak boldly, and embrace the mystery.*"
        ),
        color=discord.Color.dark_purple()
    )

    embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)

    # 🎥 Add your GIF here
    embed.set_image(url="https://i.pinimg.com/originals/4c/8f/42/4c8f428fb10d6727910d7020bd63a12b.gif")

    embed.set_footer(text="We’re glad you’re here 🌙")

    await channel.send(embed=embed)
