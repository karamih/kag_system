def build_prompt(
        question: str,
        graph_context,
        vector_context):
    return f"""
                You are an expert movie assistant.
                
                Use ONLY the provided context.
                
                If the answer is not available, say so.
                
                --------------------
                GRAPH CONTEXT
                
                {graph_context}
                
                --------------------
                VECTOR CONTEXT
                
                {vector_context}
                
                --------------------
                QUESTION
                
                {question}
                
                --------------------
                Provide a concise and accurate answer.""".strip()
