class TokenTracker:

    def __init__(self):

        self.usage = {}
    def reset(self):
      self.usage = {}
    def track(self, agent_name, response):

        metadata = response.usage_metadata

        if not metadata:
            print(f"No token metadata available for {agent_name}")
            return

        input_tokens = metadata.get("input_tokens", 0)

        output_tokens = metadata.get("output_tokens", 0)

        total_tokens = metadata.get("total_tokens", 0)

        if agent_name not in self.usage:

            self.usage[agent_name] = {
                "input_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0
            }

        self.usage[agent_name]["input_tokens"] += input_tokens

        self.usage[agent_name]["output_tokens"] += output_tokens

        self.usage[agent_name]["total_tokens"] += total_tokens

    def summary(self):

        print("\n========== TOKEN USAGE SUMMARY ==========")

        total_input = 0
        total_output = 0
        total_tokens = 0

        for agent, data in self.usage.items():

            print(f"\nAgent: {agent}")

            print(f"Input Tokens: {data['input_tokens']}")

            print(f"Output Tokens: {data['output_tokens']}")

            print(f"Total Tokens: {data['total_tokens']}")

            total_input += data["input_tokens"]

            total_output += data["output_tokens"]

            total_tokens += data["total_tokens"]

        print("\n========== OVERALL USAGE ==========")

        print("Total Input Tokens:", total_input)

        print("Total Output Tokens:", total_output)

        print("Total Tokens:", total_tokens)
# Shared tracker instance
tracker = TokenTracker()