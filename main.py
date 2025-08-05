import os
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel
from agents.run import RunConfig
from agent_tools import summarize_text, provide_study_tips, answer_academic_question

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)
model = OpenAIChatCompletionsModel(model="gpt-3.5-turbo", openai_client=client)
config = RunConfig(model=model, tracing_disabled=True)

academic_agent = Agent(
    name="AcademicAgent",
    instructions="You answer academic questions and provide study tips.",
    model=model,
    tools=[answer_academic_question, provide_study_tips]
)
summary_agent = Agent(
    name="SummaryAgent",
    instructions="You summarize small text passages.",
    model=model,
    tools=[summarize_text]
)

def main():
    print("\U0001F4DA Smart Student Agent Assistant\n")
    
    while True:
        task = input("📚 What would you like to do? (ask/ tips/ summarize) → ").lower()
        
        if task == "ask":
            question = input("❓ Enter your academic question → ")
            result = Runner.run_sync(academic_agent, question, run_config=config)
            print("\n📖 Answer:", result.final_output)
        
        elif task == "tips":
            subject = input("🎓 Enter subject for study tips → ")
            result = Runner.run_sync(academic_agent, subject, run_config=config)
            print("\n📝 Study Tips:", result.final_output)
        
        elif task == "summarize":
            text = input("📑 Enter text to summarize → ")
            result = Runner.run_sync(summary_agent, text, run_config=config)
            print("\n🔍 Summary:", result.final_output)
        
        else:
            print("\n⚠️ Invalid option! Please choose 'ask', 'tips', or 'summarize'.")
        
        again = input("\n📚 Want to continue? (yes/no): ").lower()
        if again not in ('yes', 'y'):
            print("\n🙏 Thanks for using Smart Student Agent Assistant!")
            break

if __name__ == "__main__":
    main()