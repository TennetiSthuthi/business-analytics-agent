Built a Business Analytics AI Agent using LangGraph and FastAPI that can analyze business data, use tools such as Python, and stream its responses to the frontend

                                       Overall Architecture
                                                User
                                                 ↓
                                           LangGraph Agent
                                                 ↓
                                               Llama
                                                 ↓
                                       📊 analyze_sales_data()
                                                 ↓
                                              sales.csv
                                                ↓
                                              Results
                                                ↓
                                               Llama
                                                 ↓
                                               Answer
