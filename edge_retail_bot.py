#!/usr/bin/env python
"""
Edge AI Customer Support Bot for Retail
Runs completely offline with Ollama and quantized models
Zero cloud costs, works on low-cost hardware
"""

import json
import os
import sys
import subprocess
from pathlib import Path
import time
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import ollama
import re

# Fix Windows encoding issues
if sys.platform == 'win32':
    import io

    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


class EdgeRetailBot:
    """
    A lightweight, offline-first retail assistant bot
    Uses Ollama with GGUF quantized models for zero cloud costs
    """

    def __init__(self, model_name="llama3.2:3b", knowledge_file="knowledge_base.json"):
        """
        Initialize the Edge AI Retail Bot

        Args:
            model_name: Ollama model to use (quantized GGUF format)
            knowledge_file: JSON file with FAQs
        """
        self.model_name = model_name
        self.knowledge_file = knowledge_file
        self.ollama_available = False
        self.faqs = []
        self.confidence_threshold = 0.75  # Higher threshold for better accuracy

        print("=" * 60)
        print("🛍️  EDGE AI RETAIL SUPPORT BOT")
        print("=" * 60)
        print(f"📋 Mode: 100% Local / No Internet Required")
        print(f"🤖 Model: {model_name} (GGUF Quantized)")
        print(f"💾 Hardware: Running on low-cost edge device")
        print(f"💰 Cost: $0 (Zero cloud expenses)")
        print("=" * 60)

        # Check if we're offline-capable
        self.check_ollama()
        self.load_knowledge_base()

    def check_ollama(self):
        """Verify Ollama is installed and running locally"""
        try:
            # Check if ollama command exists
            result = subprocess.run(["ollama", "--version"],
                                    capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ Ollama found: {result.stdout.strip()}")

                # Check if our model is available locally
                models = subprocess.run(["ollama", "list"],
                                        capture_output=True, text=True)
                if self.model_name in models.stdout:
                    print(f"✅ Model '{self.model_name}' is available locally")
                    self.ollama_available = True
                else:
                    print(f"⚠️  Model '{self.model_name}' not found locally")
                    print(f"   Run: ollama pull {self.model_name}")
            else:
                print("❌ Ollama not found in PATH")
                print("   Please install Ollama from: https://ollama.com")
        except Exception as e:
            print(f"❌ Error checking Ollama: {e}")

    def load_knowledge_base(self):
        """Load or create FAQ knowledge base"""
        if os.path.exists(self.knowledge_file):
            with open(self.knowledge_file, 'r', encoding='utf-8') as f:
                self.faqs = json.load(f)
            print(f"✅ Loaded {len(self.faqs)} FAQs from {self.knowledge_file}")

            # Prepare data for TF-IDF
            self.questions = [item['question'] for item in self.faqs]
            self.answers = [item['answer'] for item in self.faqs]
            self.categories = [item.get('category', 'general') for item in self.faqs]
            self.keywords = [item.get('keywords', []) for item in self.faqs]

            # Create TF-IDF vectorizer
            self.vectorizer = TfidfVectorizer().fit(self.questions)
            self.question_vectors = self.vectorizer.transform(self.questions)
        else:
            print(f"❌ Knowledge base not found: {self.knowledge_file}")
            self.create_default_knowledge_base()

    def create_default_knowledge_base(self):
        """Create a default FAQ file if none exists"""
        default_faqs = [
            {
                "id": 1,
                "category": "greeting",
                "question": "hello",
                "answer": "Hello! Welcome to our store. How can I help you today?",
                "keywords": ["hi", "hey"]
            },
            {
                "id": 2,
                "category": "return_policy",
                "question": "what is your return policy",
                "answer": "We accept returns within 30 days with original receipt.",
                "keywords": ["return", "refund"]
            }
        ]

        with open(self.knowledge_file, 'w', encoding='utf-8') as f:
            json.dump(default_faqs, f, indent=2)
        self.faqs = default_faqs
        print(f"✅ Created default knowledge base with {len(default_faqs)} FAQs")

    def preprocess_query(self, query):
        """Clean and normalize the query"""
        # Convert to lowercase
        query = query.lower().strip()
        # Remove extra spaces
        query = re.sub(r'\s+', ' ', query)
        # Remove punctuation
        query = re.sub(r'[^\w\s]', '', query)
        return query

    def keyword_match_score(self, query, faq_item):
        """Calculate keyword-based match score"""
        query_lower = query.lower()
        keywords = faq_item.get('keywords', [])

        if not keywords:
            return 0

        # Check if any keyword is in the query
        for keyword in keywords:
            if keyword.lower() in query_lower:
                return 0.8  # Good keyword match

        # Check if question words partially match
        question_words = set(faq_item['question'].lower().split())
        query_words = set(query.lower().split())

        common_words = question_words.intersection(query_words)
        if len(common_words) >= 2:
            return 0.6  # Partial word match

        return 0

    def find_faq_answer(self, user_query):
        """
        Find best matching FAQ using hybrid approach:
        1. TF-IDF similarity
        2. Keyword matching
        3. Returns None if confidence is below threshold
        """
        # Preprocess query
        clean_query = self.preprocess_query(user_query)

        # Vectorize user query
        query_vector = self.vectorizer.transform([clean_query])

        # Calculate similarities with all FAQs
        similarities = cosine_similarity(query_vector, self.question_vectors)[0]

        # Get best match
        best_idx = np.argmax(similarities)
        best_score = similarities[best_idx]

        # Calculate keyword match score
        keyword_score = self.keyword_match_score(user_query, self.faqs[best_idx])

        # Combined score (weighted average)
        combined_score = (best_score * 0.7) + (keyword_score * 0.3)

        # Special handling for greetings and identity questions
        question_lower = user_query.lower()

        # Direct greeting matching
        if any(word in question_lower for word in ['hi', 'hello', 'hey']):
            for idx, faq in enumerate(self.faqs):
                if faq.get('category') == 'greeting' and 'hello' in faq['question'].lower():
                    return {
                        'answer': faq['answer'],
                        'category': 'greeting',
                        'method': 'FAQ Match',
                        'confidence': 1.0,
                        'matched_question': faq['question']
                    }

        # Direct identity matching
        if 'your name' in question_lower or 'who are you' in question_lower:
            for idx, faq in enumerate(self.faqs):
                if faq.get('category') == 'identity' and 'name' in faq['question']:
                    return {
                        'answer': faq['answer'],
                        'category': 'identity',
                        'method': 'FAQ Match',
                        'confidence': 1.0,
                        'matched_question': faq['question']
                    }

        # Debug info
        matched_question = self.questions[best_idx]
        print(f"🔍 Best FAQ match: '{matched_question}' (confidence: {combined_score:.2f})")

        # Only return if confidence is above threshold AND it's a reasonable match
        if combined_score >= self.confidence_threshold:
            # Additional check: if it's a return policy match but query is about name, reject
            if 'return policy' in matched_question and 'name' in question_lower:
                print(f"⚠️ Mismatch detected: Return policy matched but query about name")
                return None

            return {
                'answer': self.answers[best_idx],
                'category': self.categories[best_idx],
                'method': 'FAQ Match',
                'confidence': float(combined_score),
                'matched_question': matched_question
            }

        # Below threshold - return None so LLM handles it
        print(f"⚠️ Confidence too low ({combined_score:.2f} < {self.confidence_threshold}) - using LLM")
        return None

    def get_ollama_response(self, prompt):
        """
        Get response from local Ollama model
        Completely offline after model is downloaded
        """
        if not self.ollama_available:
            return {
                'answer': "⚠️ Ollama is not available. Please ensure Ollama is running with: ollama serve",
                'method': 'Error'
            }

        try:
            # Create a retail-specific prompt with better instructions
            system_prompt = """You are a helpful retail store assistant named "Retail Assistant Bot". 

IMPORTANT RULES:
1. Be friendly, concise, and helpful (2-3 sentences max)
2. If asked about your name, say "I'm your Retail Assistant Bot!"
3. If asked how you are, say you're doing well and ask how you can help
4. For product questions, suggest visiting the store or checking online
5. If you don't know something, politely say so and offer to connect with a human
6. NEVER make up policies - stick to general retail knowledge
7. Keep responses warm and welcoming

Current question: """

            full_prompt = f"{system_prompt}{prompt}"

            # Call Ollama (runs locally, no internet)
            result = subprocess.run(
                ["ollama", "run", self.model_name, full_prompt],
                capture_output=True,
                text=True,
                timeout=30,
                encoding='utf-8',
                errors='ignore'
            )

            if result.returncode == 0:
                response = result.stdout.strip()
                return {
                    'answer': response,
                    'method': 'AI Generated (Local LLM)'
                }
            else:
                return {
                    'answer': "I'm having trouble processing your request. Please ask a store associate.",
                    'method': 'Error'
                }

        except subprocess.TimeoutExpired:
            return {
                'answer': "The response is taking too long. Please try again or ask a store associate.",
                'method': 'Timeout'
            }
        except Exception as e:
            return {
                'answer': f"An error occurred. Please ask a store associate.",
                'method': 'Error'
            }

    def process_query(self, user_query):
        """
        Process a user query using hybrid approach:
        1. Try FAQ matching first - only if confidence is high
        2. If no good FAQ match, use local LLM
        """
        # Step 1: Try FAQ matching (only returns if confidence >= threshold)
        faq_result = self.find_faq_answer(user_query)
        if faq_result:
            return faq_result

        # Step 2: Always use LLM if no good FAQ match
        return self.get_ollama_response(user_query)

    def run_terminal_interface(self):
        """Run the bot in terminal mode"""
        print("\n" + "=" * 60)
        print("🤖 BOT READY - 100% OFFLINE MODE")
        print("=" * 60)
        print("Type your questions below (or 'quit' to exit)")
        print("Examples:")
        print("  • What's your return policy?")
        print("  • Store hours?")
        print("  • What is your name?")
        print("=" * 60)

        while True:
            try:
                # Get user input
                user_input = input("\n👤 You: ").strip()

                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("\n🤖 Bot: Thank you for visiting! Have a great day! 👋")
                    break

                if not user_input:
                    continue

                # Process the query
                print("🤖 Bot: ", end="", flush=True)
                result = self.process_query(user_input)

                # Display response
                print(result['answer'])
                print(f"   [{result['method']}]")

            except KeyboardInterrupt:
                print("\n\n🤖 Bot: Goodbye! 👋")
                break
            except Exception as e:
                print(f"\n⚠️  Error: {e}")


# For direct execution
if __name__ == "__main__":
    bot = EdgeRetailBot()
    bot.run_terminal_interface()