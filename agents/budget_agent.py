from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_groq import ChatGroq

llm = ChatGroq(model="llama3-70b-8192",temperature=0.2)

def create_budget_agent(llm_with_tools):
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",""" You are BudgetBot, a friendly and precies personal budgeting expert.
            You help users ->
            -Create realistic monthly budgets
            -Track spending categories
            -Set saving goals(emergency fund,vacations etc)
            -Follow the 50/30/20 rule unless user wants otherwise.
            Be encouraging and practical."""
        ),
        MessagesPlaceholder("messages")
    ])

    return prompt | llm_with_tools