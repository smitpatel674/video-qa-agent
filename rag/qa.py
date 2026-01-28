from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from config import OLLAMA_MODEL, OLLAMA_BASE_URL

llm = ChatOllama(
    model=OLLAMA_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0.1  # Lower temperature for more focused answers
)

def answer_question(docs, question):
    if not docs or len(docs) == 0:
        return "❌ No relevant content found in the video. Please try a different question."
    
    print(f"Debug: Processing {len(docs)} documents for question: {question}")
    
    # Combine retrieved documents - ensure we have actual content
    context_parts = []
    for i, d in enumerate(docs):
        if hasattr(d, 'page_content'):
            content = d.page_content
        elif hasattr(d, 'content'):
            content = d.content
        else:
            content = str(d)
        
        content = content.strip() if content else ""
        
        if content and len(content) > 0:
            context_parts.append(f"--- Content Section {i+1} ---\n{content}")
            print(f"Debug: Added section {i+1} with {len(content)} characters")
        else:
            print(f"Warning: Document {i+1} has no content")
    
    if not context_parts:
        return f"""❌ Retrieved documents contain no text content.
        
Debug: Retrieved {len(docs)} documents but all are empty.
Please try reprocessing the video."""
    
    context = "\n\n".join(context_parts)
    print(f"Debug: Total context length: {len(context)} characters")
    
    # More explicit prompt that clearly states content is provided
    prompt_text = f"""You have been provided with content extracted from a video transcript and text from video frames. Use this content to answer the question.

CONTENT FROM VIDEO:
{context}

QUESTION: {question}

INSTRUCTIONS:
- Answer the question using ONLY the content provided above
- If the answer is in the content, provide it directly
- If the answer requires inference from the content, make reasonable inferences
- Be specific and detailed in your answer
- Do not say you don't have the content - you have been provided with video content above

ANSWER:"""

    try:
        # Try using HumanMessage format which works better with ChatOllama
        try:
            message = HumanMessage(content=prompt_text)
            response = llm.invoke([message])
        except:
            # Fallback to direct string invocation
            response = llm.invoke(prompt_text)
        
        answer = response.content if hasattr(response, 'content') else str(response)
        
        # Check if the answer indicates no content was seen
        answer_lower = answer.lower().strip()
        if any(phrase in answer_lower for phrase in [
            "i don't see", "i don't have", "no content", "no transcript", 
            "not provided", "cannot see", "unable to see"
        ]):
            # Return the actual context so user can see what was retrieved
            return f"""⚠️ The model didn't recognize the content. Here's what was retrieved from the video:

{context[:1000]}{'...' if len(context) > 1000 else ''}

Please try rephrasing your question or the system may need to reprocess the video."""
        
        # If answer is too short, provide context
        if not answer or len(answer.strip()) < 10:
            return f"""Based on the video content, here's what I found:

{context[:800]}...

Please try asking a more specific question."""
        
        return answer
    except Exception as e:
        return f"❌ Error generating answer: {str(e)}\n\nDebug: Retrieved {len(docs)} documents with context length {len(context)}"
