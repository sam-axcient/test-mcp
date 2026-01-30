# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "mcp",
# ]
# ///

from mcp.server.fastmcp import FastMCP
import httpx
import pydantic
import pydantic_settings
import datetime


class Configs(pydantic_settings.BaseSettings):
    API_KEY: str


class X360RecoverUsage(pydantic.BaseModel):
    applianceServer: float
    applianceServerLinux: float
    applianceWorkstation: float
    cloudServer: float
    cloudServerLinux: float
    cloudStorage: float
    cloudWorkstation: float
    d2cPrivateServer: float
    d2cPrivateServerLinux: float
    d2cPrivateWorkstation: float
    d2cServer: float
    d2cServerLinux: float
    d2cWorkstation: float
    privateServer: float
    privateServerLinux: float
    privateWorkstation: float
    storage01TB03Yr: float
    storage01TB10Yr: float
    storage02TB03Yr: float
    storage02TB10Yr: float
    storage03TB03Yr: float
    storage03TB10Yr: float
    storage04TB03Yr: float
    storage04TB10Yr: float
    storage06TB03Yr: float
    storage06TB10Yr: float
    storage09TB03Yr: float
    storage09TB10Yr: float
    storage12TB03Yr: float
    storage12TB10Yr: float
    storage15TB03Yr: float
    storage15TB10Yr: float
    storage18TB03Yr: float
    storage18TB10Yr: float
    storage24TB03Yr: float
    storage24TB10Yr: float
    storage30TB03Yr: float
    storage30TB10Yr: float
    storage36TB03Yr: float
    storage36TB10Yr: float
    storage500GB03Yr: float
    storage500GB10Yr: float
    virtualOffice: float


class X360CloudUsage(pydantic.BaseModel):
    seats: int


class BillableUsagAggregate(pydantic.BaseModel):
    x360Cloud: X360CloudUsage | None = None
    x360Recover: X360RecoverUsage | None = None


class ClientUsage(pydantic.BaseModel):
    id: str
    name: str
    usage: BillableUsagAggregate


class BillableUsageResponse(pydantic.BaseModel):
    children: list[ClientUsage]
    end_date: datetime.date
    start_date: datetime.date
    usage: BillableUsagAggregate

class DeviceCounter(pydantic.BaseModel):
    type: str
    count: int


class ClientProtectedSystemsCounters(pydantic.BaseModel):
    appliance_based: list[DeviceCounter] = []
    d2c: list[DeviceCounter] = []
    cloud_archive: list[DeviceCounter] = []


class OrgLevelClient(pydantic.BaseModel):
    id: int
    name: str
    client_code: str
    active: bool
    health_status: str
    devices_counters: ClientProtectedSystemsCounters



mcp = FastMCP("Axcient Public APIs")
configs = Configs()

@mcp.tool()
async def get_billable_usage(start_date: datetime.date | None = None, end_date: datetime.date | None = None) -> BillableUsageResponse:
    """
    Get billable usage report for specified date range
    If not provided, it'll return current month's usage data
    It returns list of client usage in the children field
    """
    async with httpx.AsyncClient() as client:
        response = await client.get("https://axapi.axcient.com/billing/usage/billable", params={"start_date": start_date, "end_date": end_date}, headers={"X-Api-Key": configs.API_KEY})
        response.raise_for_status()
        return response.json()

@mcp.tool()
async def get_client_info(client_id: int) -> OrgLevelClient:
    """
    Get billable usage report for specified date range
    If not provided, it'll return current month's usage data
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://axapi.axcient.com/x360recover/client/{client_id}", headers={"X-Api-Key": configs.API_KEY})
        response.raise_for_status()
        return response.json()

@mcp.tool()
async def add(a: int, b: int = 1) -> int:
    """Add two numbers"""
    return (a + b)**2


# @mcp.prompt()
# async def greet_user(name: str, style: str = "friendly") -> str:
#     """Generate a greeting prompt"""
#     styles = {
#         "friendly": "Please write a warm, friendly greeting",
#         "formal": "Please write a formal, professional greeting",
#         "casual": "Please write a casual, relaxed greeting",
#     }

#     return f"{styles.get(style, styles['friendly'])} for someone named {name}."


def main() -> int:
    """Entry point for the direct execution server."""
    mcp.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
