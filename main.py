
from agents import Runner, set_tracing_disabled, SQLiteSession
from my_agent.customer_support import assistant
import asyncio
import os
from dotenv import load_dotenv


load_dotenv()

set_tracing_disabled(True)

session = SQLiteSession("user_1", "conversations.db")

# async def main():
#     await session.clear_session()
#     user_data = await session.get_items()
#     for user in user_data:
#         print(f"{user['role']}: {user['content']}")
    

# asyncio.run(main())

while True:
    prompt = input("Enter your prompt here:")

    if prompt == "exit":
        break

    res = Runner.run_sync(
        starting_agent=assistant,
        input=prompt,
        session=session,

    )

    if res == "HANDOFF":
        print("handoff to human agent...")
        human_res = Runner.run_sync(
            assistant, prompt 
        )
    else:
        print(f"BotAgent: {res.response}")


        

    # print(res.final_output)

if __name__ == "__main__":
    main()







# ____________________________________________
# from agents import Agent, Runner, set_tracing_disabled
# from decouple import config
# from my_agent.customer_support import bot_agent, human_agent
# from dotenv import load_dotenv
# import os
# import asyncio


# set_tracing_disabled(True)
# load_dotenv()


# async def main():
#     prompt = input("Enter your querry: ")
#     result = await Runner.run(starting_agent=bot_agent, input=prompt)

#     if result == "HANDOFF":
#         print("Handoff to human agent...")
#         human_result = await Runner.run(starting_agent=human_agent, input=prompt)
#         print(f"HumanAgent: {human_result}")
#     else:
#         print(f"BotAgent: {result}")
# # result = Runner.run_sync(
# #     starting_agent=bot_agent,
# #     #input="Hello"
# # )

#     print(result.final_output)

# asyncio.run(main())
























# import chainlit as cl


# @cl.on_message
# async def main(message: cl.Message):
#     # write logic here
#     await cl.Message(
#         content=f"Received: {message.content}",
#     ).send()