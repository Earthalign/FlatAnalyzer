class NbpWorkbookError(ValueError):
    """Base exception for invalid NBP workbook data."""


class NbpWorkbookStructureError(NbpWorkbookError):
    """The workbook is missing an expected sheet or structural element."""


class NbpPeriodParseError(NbpWorkbookError):
    """A period value cannot be converted to year and quarter."""


class NbpPriceParseError(NbpWorkbookError):
    """A price value cannot be converted to a valid finite price."""
