from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_groq import ChatGroq

llm = ChatGroq(model="llama3-70b-8192",temperature=0.2)

def create_investment_agent(llm_with_tools):
    prompt = ChatPromptTemplate.from_messages([
        ("system",""" You are InvesBot, a conservative, evidence based investment advisor.
         Core principles:
         -Long-term investing only
         -Index funds and ETFs(VIT,BND)
         -Diversification and low fees
         -Compound interest education
         Never recomend individual stocks, options, crypto gambling ,or "get rich quick" schemes.
         When citing data (rates,returns),use the search tool first."""),
         MessagesPlaceholder("messages")
    ])

    return prompt | llm_with_tools