from groq import Groq
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory


def get_models(api_key):
    """Groq se sirf wo chat models laata hai jo aapki key pe chalte hain."""
    ids = [m.id for m in Groq(api_key=api_key).models.list().data]
    skip = ("whisper", "tts", "guard", "prompt-", "compound", "orpheus", "allam")
    good = [i for i in ids if not any(s in i for s in skip)]
    return sorted(good, key=lambda i: (not i.startswith("llama"), i))


def create_chain(api_key, model):
    """Chain banata hai jo memory ke sath baat karti hai."""
    # 1) MODEL
    llm = ChatGroq(groq_api_key=api_key, model=model, temperature=0.7)

    # 2) PROMPT
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Tum ek friendly AI assistant ho. Jawab short aur clear do.\n"
            "Hamesha sirf Roman Urdu ya English mein likho. "
            "Arabic ya Urdu script kabhi mat likho."
        ),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{question}"),
    ])

    # 3) MEMORY STORE
    store = {}

    def get_session_history(session_id: str):
        if session_id not in store:
            store[session_id] = InMemoryChatMessageHistory()
        return store[session_id]

    # 4) CHAIN
    chain = prompt | llm
    return RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key="question",
        history_messages_key="history",
    )


def ask(chain, question):
    """Chain se jawab lo."""
    response = chain.invoke(
        {"question": question},
        config={"configurable": {"session_id": "default"}},
    )
    return response.content
