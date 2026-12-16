import asyncio
import os
import unittest
from unittest.mock import AsyncMock, patch

import main


class TranslationLatencyTests(unittest.TestCase):
    def test_api_defaults_to_quick_translation(self):
        self.assertFalse(main.Query(text='hello').verify)

    def test_configured_provider_is_tried_first(self):
        with patch.dict(os.environ, {
            'AI_PROVIDER': 'gemini',
            'OPENROUTER_API_KEY': 'openrouter-key',
            'GEMINI_API_KEY': 'gemini-key',
        }, clear=True):
            self.assertEqual([name for name, _, _ in main.providers()], ['gemini', 'groq', 'openrouter'])

    def test_manual_verification_uses_existing_translation(self):
        review = {'passed': True, 'issues': [], 'summary': 'Meaning preserved.'}
        with patch('main.ask', new_callable=AsyncMock) as ask:
            ask.return_value = (review, 'gemini', 'test-model')
            response = asyncio.run(main.verify_translation(main.VerifyQuery(
                original='hello',
                translation='Hello.',
                simplified='Hello.',
                terms=[],
            )))

        self.assertEqual(response['verification'], review)
        self.assertEqual(response['stage'], 'Verification via gemini / test-model')
        self.assertEqual(ask.await_count, 1)
        self.assertTrue(ask.await_args.kwargs['review'])
        self.assertEqual(ask.await_args.args[2]['translation'], 'Hello.')


if __name__ == '__main__':
    unittest.main()
