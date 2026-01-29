import os
from agent import build_agent

def save_to_file(content):
    with open("scraped_results.txt", "a") as f:
        f.write("\n" + "="*50 + "\n")
        f.write(content + "\n")
    print("\n[INFO] Result saved to scraped_results.txt")

def run():
    agent = build_agent()
    messages = []
    
    print("\033[1;36m" + "="*50)
    print("Welcome to the AI Scraping Research Agent!")
    print("Commands: 'exit' to quit, 'clear' to wipe memory/screen.")
    print("="*50 + "\033[0m\n")

    while True:
        try:
            user_request = input("\033[1;32mUser > \033[0m").strip()

            if user_request.lower() in ["exit", "quit"]:
                print("\033[1;33m\nGoodbye!\033[0m")
                break
            
            if user_request.lower() == "clear":
                os.system('clear' if os.name == 'posix' else 'cls')
                messages = []
                print("\033[1;36m" + "="*50)
                print("AI Scraping Research Agent - Memory Cleared")
                print("="*50 + "\033[0m\n")
                continue

            if not user_request:
                continue

            messages.append(("user", user_request))
            
            print("\n\033[1;34m[Thinking...]\033[0m Working on your request...")
            
            result = agent.invoke({"messages": messages})
            
            # Update local messages list with the full history (includes tool calls and AI response)
            messages = result["messages"]
            
            output = messages[-1].content
            
            print("\n\033[1;35m" + "="*20 + " AGENT RESPONSE " + "="*20 + "\033[0m\n")
            print(output)
            print("\n\033[1;35m" + "="*56 + "\033[0m\n")

            # Simple save prompt for convenience
            auto_save = input("Save this response to file? (y/n): ").strip().lower()
            if auto_save == 'y':
                save_to_file(output)

        except KeyboardInterrupt:
            print("\033[1;33m\n\nInterrupted. Type 'exit' to quit.\033[0m")
        except Exception as e:
            print(f"\n\033[1;31m[ERROR] An unexpected error occurred: {e}\033[0m")

if __name__ == "__main__":
    run()
