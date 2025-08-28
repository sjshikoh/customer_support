from agents import Agent, function_tool, guardrail
from my_config.gemini_config import GEMINI_MODEL
from tools.order_tools import get_order_status
from guardrails.guardrail_checks import guard_offensive, guard_negative
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX



human_agent = Agent(
    name= "Customer Support Bot",
    instructions="You receive and replies escalated queries.",
    model=GEMINI_MODEL,
    handoff_description="This is helpful human agent."

)

bot_agent = Agent(
    name= "Customer Support Bot",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX} 
    You are a customer support agent. Assist users with FAQs, lookup for order status and escalate to human agent if needed.
    """,
    model=GEMINI_MODEL,
    handoffs=[human_agent]
)