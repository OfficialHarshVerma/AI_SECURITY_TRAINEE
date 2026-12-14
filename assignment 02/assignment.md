
# Assignment 2 – AI Security Engineer Trainee

**Name:** Harsh Verma  
**Position:** AI Security Engineer Trainee  
**Company:** AccuKnox

---

## 1. Self-Assessment

### 1.1 Proficiency Ratings

| Domain | Rating (A/B/C) |
|---|---|
| Large Language Models (LLMs) | B |
| Deep Learning | C |
| Artificial Intelligence (AI) | B |
| Machine Learning (ML) | B |

### 1.2 Explanation of Ratings

#### Large Language Models (LLMs)
I have build multiple application or personal projects using local llms as well as apis. And i believe i can work pretty well applications that requires an llm. I have multimodal system, Rag system, MCP, Fastapi and some other experiences so i have some base to say this. 

#### Deep Learning
I do have some exposure but haven't genuienly studied enough and applied enough of this. 

#### Artificial Intelligence (AI)
Made various AI related applications, also the applied AI right now is usually just dealing with llms so i think B is good.

#### Machine Learning (ML)
Done multiple Machine Learning process during the time i was learning the Machine learning including the multiple algoriths to the mathematical implementation of those algos to multiple tutorial projects to some personal projects as well.

---

## 2. LLM-Based Chatbot Architecture

### 2.1 Introduction
Simply saying, the chatbot is a conversational AI that can help any user by generating text to the user's query. Usually any company would make their application related chatbot, for example a cricket related 

### 2.2 Key Architectural Components

#### 1. User Interface
A fully fledged application it will have a frontend for the user which is the user interface which is directly or ususally through an API is connected the backend of the system. 

#### 2. API Layer
The API layer is there for the frontend to communicate to the backend and get the process done so that there's no load at the frontend, handles http requests, manages authentication of the user and also it created a layer of security for the backend because everything sensitive is in the backend. 

#### 3. LLM / Inference Engine
The heart of the application since it generated every answer for the output. The llm itself has to be very carefully made into giving the correct answer and stay in it's pool. The context it hold, the memory, tools, prompts, and even the consistency and much more has to be taken care of here. 

#### 4. Prompt Engineering
The prompt make sure the llm stays in it's limit and also what and how the generation of the answer is going to be. The prompt engineer itself became a mainstream job title after the chatbots became popular, that's how much importance it holds.

#### 5. Conversation Memory
The llm does not have any memory, it has context and it's limited, so we make sure we create a short term and long term memory for the llm which is just what it takes it in the context with every conversation. The RAG model also comes into play when we talk about context because it's a architecture where we give llm the context ourself and it can retrieve the relevant info from that and use it as a context for giving the answer. 


#### 8. Retrieval-Augmented Generation (RAG)
The RAG architecture is as I stated. In RAG, we give a big context in the application and store it somewhere. Now when the LLM needs a certain part of the context, it can search through that particular database and fetch the important and relevant context from that and use that as a context to generate relevant answer. 

In this, there is a concept of semantic search where the tokens or the words are converted into vectors. Vectors are nothing but mathematical representation of tokens which holds their semantic meaning. The semantic meaning means that even though the two words are different, if their meanings are similar, then that means their vectors are going to be very similar looking. So to find anything similar, we do semantic search. So in the RAG module, what we do is we take the context, break it down in small chunks because of the context length. So only a part of the whole context will go to the LLM. So we chunk it down. Then we vectorize it using a vectorizer and then store it in a vector store. Why do we use vector store instead of any usual normal database? Because vector stores provide us with a vector search and an efficient retrieval system within it.

To convert the tokens into vectors, we use models that can do that called embedding models. The retriever get's semantically correct chunk to the llm and the placeholder in the prompt is replaced by it. Giving it the right and enough context to generate a correct answer.

#### 9. Tools and External API Integration
The llm can use tools if the user may need them to. The tools are extension abilities for the llm that the llm choose to execute when it finds the need to. This is what differentiated a normal llm to an agent. An agent has the ability to do some work on it's own. In short, it has tools it can use whenever he finds the need to. 

#### 10. Security and Monitoring
Now various security concerns can be there, including the direct and indirect ingestion, then malware, fake requests to fill your throughput, authentication, Api limits,  etc. Various security checks are applied to in multiple places to make the application secure. 

The application after deployment needs care because the same code that worked before will not in production sometimes and the real world concerns hits after production. So, a constant monitoring is needed to see that actual cost, API calls, requests, ingestions, security issues, overdrives, latency, etc.

### 2.3 High-Level Architecture Diagram
![LLM Chatbot Architecture](High_Level_Diagram.png)


---

## 3. Vector Databases
In a Chatbot or a RAG system, we convert the tokens into vectors that hold semantic meaning to do the semantic search. Meaning that two lines having the same meaning even though their spellings may be different will have very similar vectors so the similarity search works. 

### What is Vector Database?
Vector database is a specialised database which has all the normal features of a database but is specialised to work with the vectors and also have the retrieval system specified to the vectors. The similarity based semantic search becomes very easy and simple with the vector database.

some of the most popular vector databases are- 

1. ChromaDB
2. Qdrant
3. Milvus
4. Pinecone

### The problem - 

Let's say we want to make an application where the users will upload -

- PDF documents
- College notes
- Research papers
- Technical documentation
- Personal text files

Users then can ask question in natural language and have a proper conversation about these documents. 
So, Let's see what do we need here -

- Support multiple users.
- Store thousands of documents.
- Retrieve relevant information quickly.
- Support metadata filtering.
- Run locally or on an affordable server.
- Integration with Python, FastAPI and LangChain.

so we need a fast, reliable, that can work with thousands of documents, supports filtering, have faster retrieval and is cost effective.

Here, I'll choose : Qdrant

## Why Qdrant?

- Supports similarity based searching and does it effeciently
- Has Metadata(All the other data that can be stored so that we can filter using that) filtering
- Open source so that we can run this database locally instead of paying for a cloud services.
- Has python integration
- Scalability is high and it is already being used in many enterprise level applications.