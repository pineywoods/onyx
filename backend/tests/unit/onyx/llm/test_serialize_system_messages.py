"""Leading system messages reach the provider as one message."""

from onyx.chat.models import PromptMetadata
from onyx.llm.interfaces import LLMConfig
from onyx.llm.model_request import SystemMessage, UserMessage, serialize_request
from onyx.llm.models import GenerationRequest
from onyx.llm.models import SystemMessage as CanonicalSystemMessage
from onyx.llm.models import UserMessage as CanonicalUserMessage

_CONFIG = LLMConfig(
    model_provider="litellm_proxy",
    model_name="qwen3-27b",
    temperature=0.7,
    max_input_tokens=128000,
)


def _system(text: str, cacheable: bool = True) -> CanonicalSystemMessage:
    return CanonicalSystemMessage(
        content=text, cacheable=cacheable, metadata=PromptMetadata(token_count=1)
    )


def _user(text: str) -> CanonicalUserMessage:
    return CanonicalUserMessage(content=text, metadata=PromptMetadata(token_count=1))


def test_leading_system_messages_are_merged() -> None:
    messages, prefix = serialize_request(
        GenerationRequest(
            messages=[_system("Base prompt."), _system("User info."), _user("Hi")]
        ),
        _CONFIG,
    )

    assert [type(message) for message in messages] == [SystemMessage, UserMessage]
    first = messages[0]
    assert isinstance(first, SystemMessage)
    assert first.content == "Base prompt.\n\nUser info."
    assert prefix == 1


def test_merged_message_is_not_cacheable_when_a_part_is_not() -> None:
    _, prefix = serialize_request(
        GenerationRequest(
            messages=[_system("Base prompt."), _system("Volatile.", cacheable=False)]
        ),
        _CONFIG,
    )

    assert prefix == 0


def test_hosted_provider_keeps_separate_system_messages() -> None:
    messages, _ = serialize_request(
        GenerationRequest(messages=[_system("Base prompt."), _system("User info.")]),
        _CONFIG.model_copy(update={"model_provider": "openai"}),
    )

    assert len(messages) == 2


def test_single_system_message_is_unchanged() -> None:
    messages, prefix = serialize_request(
        GenerationRequest(messages=[_system("Base prompt."), _user("Hi")]),
        _CONFIG,
    )

    assert len(messages) == 2
    assert prefix == 1
