import unittest
from unittest.mock import patch, MagicMock

# Import the business logic functions from logic.py
from logic import generate_alternative_route, generate_artisan_workshops, generate_chat_reply

class TestRootsAndRoutesApp(unittest.TestCase):
    
    @patch('logic.genai.Client')
    def test_generate_alternative_route(self, MockClient):
        # 1. Arrange: Setup the mock to simulate Gemini API response
        mock_response = MagicMock()
        mock_response.text = "Here is a hidden gem alternative to the crowded shrine."
        
        mock_client_instance = MockClient.return_value
        mock_client_instance.models.generate_content.return_value = mock_response
        
        # 2. Act: Call our function
        result = generate_alternative_route(
            hotspot="Fushimi Inari", 
            destination="Kyoto", 
            pace="Relaxed", 
            persona="The Historian", 
            api_key="fake-test-key"
        )
        
        # 3. Assert: Verify the response and that the API was called correctly
        self.assertEqual(result, "Here is a hidden gem alternative to the crowded shrine.")
        mock_client_instance.models.generate_content.assert_called_once()
        
        # Check that the prompt formatting included our inputs
        called_args = mock_client_instance.models.generate_content.call_args
        prompt_used = called_args.kwargs['contents']
        self.assertIn("Fushimi Inari", prompt_used)
        self.assertIn("Kyoto", prompt_used)
        self.assertIn("The Historian", prompt_used)

    @patch('logic.genai.Client')
    def test_generate_artisan_workshops(self, MockClient):
        # Arrange
        mock_response = MagicMock()
        mock_response.text = "1. Traditional Weaving Masterclass"
        
        mock_client_instance = MockClient.return_value
        mock_client_instance.models.generate_content.return_value = mock_response
        
        # Act
        result = generate_artisan_workshops("Textiles & Weaving", "Oaxaca", "fake-test-key")
        
        # Assert
        self.assertEqual(result, "1. Traditional Weaving Masterclass")
        
    @patch('logic.genai.Client')
    def test_generate_chat_reply(self, MockClient):
        # Arrange
        mock_response = MagicMock()
        mock_response.text = "Greetings, traveler!"
        
        mock_client_instance = MockClient.return_value
        mock_client_instance.models.generate_content.return_value = mock_response
        
        test_history = [
            {"role": "system", "content": "You are a Roman baker."},
            {"role": "user", "content": "How do you make bread?"}
        ]
        
        # Act
        result = generate_chat_reply(test_history, "fake-test-key")
        
        # Assert
        self.assertEqual(result, "Greetings, traveler!")
        
        # Verify the history string formatting
        called_args = mock_client_instance.models.generate_content.call_args
        history_used = called_args.kwargs['contents']
        self.assertIn("system: You are a Roman baker.", history_used)
        self.assertIn("user: How do you make bread?", history_used)

if __name__ == '__main__':
    unittest.main()