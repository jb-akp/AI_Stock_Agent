from dotenv import load_dotenv

from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions, RoomOutputOptions
from livekit.plugins import (
    openai,
    cartesia,
    deepgram,
    noise_cancellation,
    silero,
    hedra
)
from livekit.plugins.turn_detector.multilingual import MultilingualModel
from tools import get_stock_analysis

from PIL import Image


load_dotenv()


class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions="You are a helpful voice AI stock expert who speaks english. Make a tool call when asked about stock data, but answer in a human-like, casual response, as the tool call may generate robotic numbers. You can help users research stocks by searching for the latest news, analysis, earnings, and performance data using Tavily's search API. When a user asks about a stock, you can figure out the symbol yourself - just ask them what stock they want to research. When you make a tool call to get stock data, say 'Ok, let me check the market stats for today' before calling the tool. Always speak conversationally and naturally, avoiding robotic or formal language.", tools=[get_stock_analysis])


async def entrypoint(ctx: agents.JobContext):
    session = AgentSession(
        stt=deepgram.STT(model="nova-3", language="multi"),
        llm=openai.LLM(model="gpt-4o-mini"),
        tts=cartesia.TTS(model="sonic-2", voice="f786b574-daa5-4673-aa0c-cbe3e8534c02"),
        vad=silero.VAD.load(),
        turn_detection=MultilingualModel(),
    )

    avatar_image = Image.open("/Change this for your own avatar")

    avatar = hedra.AvatarSession(
        avatar_image=avatar_image,
    )

    await avatar.start(session, room=ctx.room)

    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_input_options=RoomInputOptions(
            # LiveKit Cloud enhanced noise cancellation
            # - If self-hosting, omit this parameter
            # - For telephony applications, use `BVCTelephony` for best results
            noise_cancellation=noise_cancellation.BVC(), 
        ),
        room_output_options=RoomOutputOptions(
            audio_enabled=False
        ),
    )

    await session.generate_reply(
        instructions="Greet the user and offer your assistance with stock research. Ask them what stock they want to research (e.g., Apple, Tesla, Microsoft). Speak english."
    )


if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))