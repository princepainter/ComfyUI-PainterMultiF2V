from .PainterMultiF2V import NODE_CLASS_MAPPINGS as PainterMultiF2V_MAPPINGS
from .PainterMultiF2V import NODE_DISPLAY_NAME_MAPPINGS as PainterMultiF2V_DISPLAY_NAMES
from .PainterCombineFromBatch import NODE_CLASS_MAPPINGS as PainterCombineFromBatch_MAPPINGS
from .PainterCombineFromBatch import NODE_DISPLAY_NAME_MAPPINGS as PainterCombineFromBatch_DISPLAY_NAMES
from .PainterPrompt import NODE_CLASS_MAPPINGS as PainterPrompt_MAPPINGS
from .PainterPrompt import NODE_DISPLAY_NAME_MAPPINGS as PainterPrompt_DISPLAY_NAMES

NODE_CLASS_MAPPINGS = {}
NODE_CLASS_MAPPINGS.update(PainterMultiF2V_MAPPINGS)
NODE_CLASS_MAPPINGS.update(PainterCombineFromBatch_MAPPINGS)
NODE_CLASS_MAPPINGS.update(PainterPrompt_MAPPINGS)

NODE_DISPLAY_NAME_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS.update(PainterMultiF2V_DISPLAY_NAMES)
NODE_DISPLAY_NAME_MAPPINGS.update(PainterCombineFromBatch_DISPLAY_NAMES)
NODE_DISPLAY_NAME_MAPPINGS.update(PainterPrompt_DISPLAY_NAMES)

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
