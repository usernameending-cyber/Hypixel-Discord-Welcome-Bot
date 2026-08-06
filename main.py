import discord
import asyncio

with open('key.txt', 'r', encoding='utf-8') as file:
    token = file.readline().strip()
print(token)

class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):
        print(f'Message from {message.author}: {message.content}')

    async def on_member_join(self, member):
        print(f"{member} joined")
        channel = client.get_channel(1443835427952791676)
        if channel is None:
            return

        await channel.send(f"Welcome {member.mention}, what is your Minecraft IGN?")

        def check(message):
            return (
                message.author == member and
                message.channel == channel )

        try:
            response = await self.wait_for(
                "message",
                check=check,
                timeout=60
            )        
            ign = response.content
            await member.edit(nick=ign)
            print(ign)
        except asyncio.TimeoutError:
            me = "869279322106646588"
            await channel.send(f"Hey <@{me}>, {member.mention} took too long to respond, youve gotta do it manually")




intents = discord.Intents.default()
intents.message_content = True
intents.members = True


client = MyClient(intents=intents)
client.run(token)

