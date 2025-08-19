# apps/server/exceptions.py

class InvalidLLMApiKeyException(Exception):
    pass

class PlannerEmptyTasksException(Exception):
    pass

class SynthesizerException(Exception):
    pass

class ToolEnvKeyException(Exception):
    pass

class ToolException(Exception):
    pass

class TranscriberException(Exception):
    pass
