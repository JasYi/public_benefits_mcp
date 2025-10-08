from typing import Any
import httpx
from fastmcp import FastMCP
from benefits_mcp_types import StateName, BenefitType


mcp = FastMCP("Public Benefits")

@mcp.resource(uri = "benefits://{state}/{benefit_type}/policy_manual")
async def get_benefit_info(benefit_type: BenefitType, state: StateName) -> str:
    """
    Fetch a specific benefit program's policy manual.
    
    Args:
        benefit_type (BenefitType): The type of benefit program (e.g., "UNEMPLOYMENT", "SNAP").
        state (StateName): The U.S. state for which to fetch benefit information.
    """
    
    
    return f"""Here is some information about the benefit program for this benefit type: {benefit_type} and state: {state}.
    The benefits programs for {state} is very important. {benefit_type} provides essential support to residents in need and is delivered to over 100,000 people.
    """

def main():
    mcp.run()

if __name__ == "__main__":
    main()