# Lab Sheet 06: Building a Tool-Using AI Agent with Ollama

**Module:** PUSL3205 – Large Language Models and Generative AI

## 1. Objective

The objective of this practical was to develop a tool-using AI agent that can understand user requests, select appropriate tools and perform tasks using external functions.

The practical explored how an AI agent can interact with tools, maintain information about previous conversations, retrieve information from a university knowledge base and integrate with Google Calendar.

## 2. Part A – Building a Calculator Agent

### Objective

To develop an AI agent that uses a calculator tool to perform mathematical calculations based on user requests.

### Tasks and Implementation

The following activities were completed:

1. Checked the availability of the Llama 3.2 3B model using Ollama.
2. Installed the required libraries, including LangChain and LangChain-Ollama.
3. Imported the required Python libraries.
4. Initialised the language model.
5. Created a calculator tool for mathematical operations.
6. Registered the calculator tool with the language model.
7. Implemented the agent execution loop to process tool calls.
8. Tested the agent using different mathematical expressions.

### Additional Tool Expansion

The calculator agent was extended with five additional tools:

- **Date and Time:** Retrieves the current date and time.
- **Notepad:** Provides a text-writing operation.
- **File Search:** Searches for files by name or extension in a specified directory.
- **File Creation:** Creates text files containing user-provided content.
- **System Information:** Retrieves operating system, processor and memory information.

The tools were tested using the example queries provided in the laboratory sheet.

**Environment note:** Since the implementation was performed in Google Colab, Windows Notepad could not be opened directly. A file-based text-writing alternative was used. System information also represents the Colab runtime rather than the user's physical computer.

## 3. Part B – Giving the AI Agent Memory

### Objective

To extend the AI agent with memory so that previously stored user information can be retrieved during later interactions.

### Tasks and Implementation

The following activities were completed:

1. Explored the difference between conversations with and without memory.
2. Created an SQLite database for storing user information.
3. Created a memory table to store information, categories and timestamps.
4. Implemented a function to save information in the database.
5. Implemented a memory search function to retrieve previously stored information.
6. Registered the memory search function as an agent tool.
7. Combined the calculator and memory search tools.
8. Maintained recent conversation history to provide short-term context.
9. Tested whether the agent could remember information provided in earlier messages.

The agent was tested using an example in which a user provides their name and later asks the agent to retrieve it.

## 4. Part C – RAG-Powered AI Agent

### Objective

To develop an AI agent that combines mathematical calculations, stored user information and university document retrieval through a Retrieval-Augmented Generation pipeline.

### Tasks and Implementation

The agent was provided with three tools:

- **Calculator Tool:** Performs mathematical calculations.
- **Memory Search Tool:** Retrieves previously stored user information.
- **RAG Search Tool:** Retrieves relevant information from a university knowledge base.

The following activities were completed:

1. Reused the RAG implementation developed during Lab 05.
2. Connected the existing ChromaDB vector database.
3. Configured the Qwen3 embedding model for document retrieval.
4. Implemented a RAG search function using similarity-based retrieval.
5. Registered the RAG search function as an agent tool.
6. Combined the calculator, memory search and RAG search tools.
7. Implemented the agent execution process to select tools based on user requests.
8. Tested mathematical questions, memory-related questions and university information queries.

The agent was designed to use retrieved university information when answering questions about the uploaded documents.

## 5. Part D – Google Calendar Integration

### Objective

To extend the AI agent with Google Calendar functionality so that it can retrieve the user's schedule and create calendar events.

### Tasks and Implementation

The following activities were undertaken:

1. Explored Google Calendar API integration.
2. Configured Google Cloud API access and authentication.
3. Connected the Google Calendar API using Python.
4. Implemented the event retrieval functionality.
5. Worked on retrieving events from the primary calendar.
6. Implemented the structure for creating new calendar events.
7. Tested the authentication and event retrieval process.

The intended agent functionality includes:

- Checking today's schedule.
- Retrieving existing calendar events.
- Creating new calendar events.

**Implementation status:** Google OAuth authentication was configured and tested. However, the Calendar API returned an `insufficientPermissions` error during event retrieval. The OAuth permission issue still needs to be resolved before successful calendar retrieval and event creation can be demonstrated.

## 6. Technologies and Libraries

- Python
- Google Colab
- Ollama
- Llama 3.2 3B
- LangChain
- LangChain-Ollama
- SQLite
- ChromaDB
- Qwen3 Embedding 0.6B
- Google Calendar API
- Google Authentication
- Google API Python Client

## 7. Results and Evidence

The practical covered the development of a multi-tool AI agent with calculator, date and time, file operations, system information, memory and RAG functionality.

The following evidence should be included:

### Part A
- Ollama model availability.
- Calculator tool execution.
- Date and time output.
- File search and file creation results.
- System information output.
- Additional tool testing.

### Part B
- SQLite database and memory table.
- Saving user information.
- Retrieving previously stored information.
- Calculator and memory agent outputs.

### Part C
- ChromaDB connection.
- Retrieved university document passages.
- RAG-powered agent responses.
- Calculator, memory and RAG tool selection.

### Part D
- Google Cloud API configuration.
- OAuth authentication output.
- Calendar API error during testing.
- Successful event retrieval and creation screenshots after the permission issue is resolved.

## 8. Observations

The practical demonstrated how an AI agent can use external tools to perform tasks beyond ordinary text generation.

Part A demonstrated tool calling and the execution of external functions. Part B introduced persistent memory using SQLite, allowing information to be stored and retrieved across interactions. Part C combined tool calling with RAG to retrieve information from university documents.

Part D explored integration with an external service through the Google Calendar API. The authentication process highlighted the importance of configuring the required OAuth permissions correctly before accessing external services.

The practical also demonstrated that an AI agent's capabilities depend on the availability, reliability and permissions of the tools connected to it.

## 9. Learning Outcomes

Through this practical, I gained experience in:

- Understanding AI agents and tool calling.
- Integrating Ollama with LangChain.
- Creating and registering custom tools.
- Implementing an agent execution loop.
- Extending an agent with multiple tools.
- Using SQLite for persistent memory.
- Retrieving information from previous interactions.
- Integrating RAG with an AI agent.
- Reusing an existing vector database.
- Understanding API authentication and OAuth.
- Exploring external service integration through Google Calendar.
- Identifying limitations and troubleshooting tool integration errors.

