class FundingFinderAgent:
    """Agent for finding funding"""

    def __init__(self):

        self.URLS = ["https://www.ukri.org/opportunity/"]

    async def invoke(self) -> str:
        """Invoke Agent to returns urls to funding options"""
        return self.URLS
