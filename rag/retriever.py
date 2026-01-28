def retrieve_docs(db, query, k=4):
    """
    Retrieve relevant documents from the vector database.
    Returns documents sorted by relevance.
    """
    try:
        # Get documents with similarity scores
        docs_with_scores = db.similarity_search_with_score(query, k=k)
        
        if not docs_with_scores:
            print("Warning: similarity_search_with_score returned empty, trying fallback")
            # Fallback to regular search
            docs = db.similarity_search(query, k=k)
            print(f"Debug: Fallback search returned {len(docs)} docs")
            return docs
        
        print(f"Debug: Retrieved {len(docs_with_scores)} documents with scores")
        
        # Don't filter by score - return all retrieved docs
        # FAISS scores can vary, so let's return all results
        filtered_docs = [doc for doc, score in docs_with_scores]
        
        # Validate docs have content
        valid_docs = []
        for doc in filtered_docs:
            if hasattr(doc, 'page_content'):
                content = doc.page_content
                if content and content.strip() and len(content.strip()) > 0:
                    valid_docs.append(doc)
                    print(f"Debug: Valid doc with {len(content)} chars")
                else:
                    print(f"Warning: Doc has empty page_content")
            else:
                print(f"Warning: Doc missing page_content attribute")
        
        if not valid_docs:
            print("Warning: No valid documents after filtering")
            # Return original docs anyway
            return filtered_docs
        
        print(f"Debug: Returning {len(valid_docs)} valid documents")
        return valid_docs
    except Exception as e:
        print(f"Error retrieving documents: {e}")
        import traceback
        traceback.print_exc()
        # Try fallback
        try:
            docs = db.similarity_search(query, k=k)
            print(f"Debug: Fallback search returned {len(docs)} docs")
            return docs
        except Exception as e2:
            print(f"Fallback also failed: {e2}")
            return []
