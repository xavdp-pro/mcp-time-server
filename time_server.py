#!/usr/bin/env python3
"""
MCP Server for Time Management
Provides real-time temporal information to AI agents using UTC and ISO 8601 standards
"""

import asyncio
import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional
from datetime import datetime, timedelta, timezone
import calendar

# MCP SDK
try:
    from mcp.server import Server
    from mcp.types import Tool, TextContent
except ImportError:
    logging.warning("MCP SDK not available")
    Server = None
    Tool = None
    TextContent = None

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("time-server-mcp")

# Initialize MCP server
if Server:
    app = Server("time-server")
else:
    app = None


# ============================================================================
# Time Functions
# ============================================================================

def get_current_time() -> Dict[str, Any]:
    """
    Get current time in UTC (ISO 8601 format)

    Returns:
        Dict with current time in UTC (ISO 8601)
    """
    now = datetime.now(timezone.utc)
    return {
        "success": True,
        "current_time_utc": now.isoformat(),
        "timestamp": now.timestamp(),
        "timezone": "UTC",
        "format": "ISO 8601"
    }


def calculate_future_time(
    hours: int = 0,
    minutes: int = 0,
    seconds: int = 0
) -> Dict[str, Any]:
    """
    Calculate a future time from current time

    Args:
        hours: Number of hours to add (default: 0)
        minutes: Number of minutes to add (default: 0)
        seconds: Number of seconds to add (default: 0)

    Returns:
        Dict with calculated future time in UTC (ISO 8601)
    """
    now = datetime.now(timezone.utc)
    delta = timedelta(hours=hours, minutes=minutes, seconds=seconds)
    future_time = now + delta

    return {
        "success": True,
        "current_time_utc": now.isoformat(),
        "future_time_utc": future_time.isoformat(),
        "delta": {
            "hours": hours,
            "minutes": minutes,
            "seconds": seconds,
            "total_seconds": delta.total_seconds()
        },
        "format": "ISO 8601"
    }


def calculate_past_time(
    hours: int = 0,
    minutes: int = 0,
    seconds: int = 0
) -> Dict[str, Any]:
    """
    Calculate a past time from current time

    Args:
        hours: Number of hours to subtract (default: 0)
        minutes: Number of minutes to subtract (default: 0)
        seconds: Number of seconds to subtract (default: 0)

    Returns:
        Dict with calculated past time in UTC (ISO 8601)
    """
    now = datetime.now(timezone.utc)
    delta = timedelta(hours=hours, minutes=minutes, seconds=seconds)
    past_time = now - delta

    return {
        "success": True,
        "current_time_utc": now.isoformat(),
        "past_time_utc": past_time.isoformat(),
        "delta": {
            "hours": hours,
            "minutes": minutes,
            "seconds": seconds,
            "total_seconds": delta.total_seconds()
        },
        "format": "ISO 8601"
    }


def time_difference(
    start_time: str,
    end_time: str
) -> Dict[str, Any]:
    """
    Calculate time difference between two ISO 8601 timestamps

    Args:
        start_time: Start time in ISO 8601 format
        end_time: End time in ISO 8601 format

    Returns:
        Dict with time difference in various units
    """
    try:
        start = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
        end = datetime.fromisoformat(end_time.replace('Z', '+00:00'))
        
        # Ensure both are timezone-aware
        if start.tzinfo is None:
            start = start.replace(tzinfo=timezone.utc)
        if end.tzinfo is None:
            end = end.replace(tzinfo=timezone.utc)
        
        diff = end - start
        total_seconds = int(diff.total_seconds())
        
        # Calculate components
        days = diff.days
        # Calculate remaining seconds after removing days
        remaining_seconds = abs(total_seconds) - abs(days * 86400)
        hours, remainder = divmod(remaining_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        # Adjust sign for hours/minutes/seconds if negative
        if total_seconds < 0:
            hours = -hours
            minutes = -minutes
            seconds = -seconds
        
        return {
            "success": True,
            "start_time": start.isoformat(),
            "end_time": end.isoformat(),
            "difference": {
                "total_seconds": total_seconds,
                "days": days,
                "hours": hours,
                "minutes": minutes,
                "seconds": seconds,
                "is_negative": total_seconds < 0
            },
            "human_readable": f"{abs(days)} days, {abs(hours)} hours, {abs(minutes)} minutes, {abs(seconds)} seconds"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "Invalid ISO 8601 format. Expected format: YYYY-MM-DDTHH:MM:SS[Z|+HH:MM]"
        }


def get_calendar_info(date: Optional[str] = None) -> Dict[str, Any]:
    """
    Get calendar information for a specific date

    Args:
        date: Date in ISO 8601 format (optional, defaults to today)

    Returns:
        Dict with calendar information
    """
    try:
        if date:
            target_date = datetime.fromisoformat(date.replace('Z', '+00:00'))
            if target_date.tzinfo is None:
                target_date = target_date.replace(tzinfo=timezone.utc)
        else:
            target_date = datetime.now(timezone.utc)
        
        # Get calendar information
        year = target_date.year
        month = target_date.month
        day = target_date.day
        weekday = target_date.weekday()  # 0 = Monday, 6 = Sunday
        weekday_name = calendar.day_name[weekday]
        month_name = calendar.month_name[month]
        days_in_month = calendar.monthrange(year, month)[1]
        day_of_year = target_date.timetuple().tm_yday
        week_number = target_date.isocalendar()[1]
        
        return {
            "success": True,
            "date_utc": target_date.isoformat(),
            "year": year,
            "month": month,
            "month_name": month_name,
            "day": day,
            "weekday": weekday,
            "weekday_name": weekday_name,
            "days_in_month": days_in_month,
            "day_of_year": day_of_year,
            "week_number": week_number,
            "is_leap_year": calendar.isleap(year)
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "Invalid ISO 8601 format. Expected format: YYYY-MM-DD[THH:MM:SS[Z|+HH:MM]]"
        }


def format_time(
    datetime_str: str,
    format_type: str = "iso8601"
) -> Dict[str, Any]:
    """
    Format a datetime string according to different formats

    Args:
        datetime_str: Datetime in ISO 8601 format
        format_type: Format type (iso8601, rfc2822, unix_timestamp, human_readable)

    Returns:
        Dict with formatted datetime
    """
    try:
        dt = datetime.fromisoformat(datetime_str.replace('Z', '+00:00'))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        
        formatted = {
            "success": True,
            "original": datetime_str,
            "iso8601": dt.isoformat(),
            "unix_timestamp": int(dt.timestamp())
        }
        
        if format_type == "rfc2822":
            # RFC 2822 format
            formatted["rfc2822"] = dt.strftime("%a, %d %b %Y %H:%M:%S %z")
        elif format_type == "human_readable":
            formatted["human_readable"] = dt.strftime("%A, %B %d, %Y at %H:%M:%S UTC")
        elif format_type == "date_only":
            formatted["date_only"] = dt.strftime("%Y-%m-%d")
        elif format_type == "time_only":
            formatted["time_only"] = dt.strftime("%H:%M:%S")
        
        formatted["format_type"] = format_type
        return formatted
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "Invalid ISO 8601 format or format_type"
        }


# ============================================================================
# MCP Tool Definitions
# ============================================================================

if Tool:
    TOOLS = [
        Tool(
            name="get_current_time",
            description="Get the current time in UTC (ISO 8601 format). Returns the real system time, not simulated data.",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="calculate_future_time",
            description="Calculate a future time from the current time by adding hours, minutes, and/or seconds",
            inputSchema={
                "type": "object",
                "properties": {
                    "hours": {
                        "type": "integer",
                        "description": "Number of hours to add (default: 0)",
                        "default": 0
                    },
                    "minutes": {
                        "type": "integer",
                        "description": "Number of minutes to add (default: 0)",
                        "default": 0
                    },
                    "seconds": {
                        "type": "integer",
                        "description": "Number of seconds to add (default: 0)",
                        "default": 0
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="calculate_past_time",
            description="Calculate a past time from the current time by subtracting hours, minutes, and/or seconds",
            inputSchema={
                "type": "object",
                "properties": {
                    "hours": {
                        "type": "integer",
                        "description": "Number of hours to subtract (default: 0)",
                        "default": 0
                    },
                    "minutes": {
                        "type": "integer",
                        "description": "Number of minutes to subtract (default: 0)",
                        "default": 0
                    },
                    "seconds": {
                        "type": "integer",
                        "description": "Number of seconds to subtract (default: 0)",
                        "default": 0
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="time_difference",
            description="Calculate the time difference between two ISO 8601 timestamps",
            inputSchema={
                "type": "object",
                "properties": {
                    "start_time": {
                        "type": "string",
                        "description": "Start time in ISO 8601 format (e.g., 2025-01-15T14:30:00Z)"
                    },
                    "end_time": {
                        "type": "string",
                        "description": "End time in ISO 8601 format (e.g., 2025-01-15T16:45:00Z)"
                    }
                },
                "required": ["start_time", "end_time"]
            }
        ),
        Tool(
            name="get_calendar_info",
            description="Get calendar information for a specific date (day of week, days in month, etc.)",
            inputSchema={
                "type": "object",
                "properties": {
                    "date": {
                        "type": "string",
                        "description": "Date in ISO 8601 format (optional, defaults to today). Can be just date (YYYY-MM-DD) or full datetime."
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="format_time",
            description="Format a datetime string according to different formats (ISO 8601, RFC 2822, human readable, etc.)",
            inputSchema={
                "type": "object",
                "properties": {
                    "datetime_str": {
                        "type": "string",
                        "description": "Datetime in ISO 8601 format"
                    },
                    "format_type": {
                        "type": "string",
                        "description": "Format type: iso8601, rfc2822, human_readable, date_only, time_only (default: iso8601)",
                        "enum": ["iso8601", "rfc2822", "human_readable", "date_only", "time_only"],
                        "default": "iso8601"
                    }
                },
                "required": ["datetime_str"]
            }
        )
    ]
else:
    TOOLS = []


# ============================================================================
# MCP Server Handlers
# ============================================================================

if app:
    @app.list_tools()
    async def list_tools() -> List[Tool]:
        return TOOLS

    @app.call_tool()
    async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
        try:
            if name == "get_current_time":
                result = get_current_time()
                
                response = f"""🕐 Current Time (UTC)

Time: {result['current_time_utc']}
Timestamp: {result['timestamp']}
Timezone: {result['timezone']}
Format: {result['format']}
"""
                return [TextContent(type="text", text=response)]

            elif name == "calculate_future_time":
                result = calculate_future_time(
                    arguments.get("hours", 0),
                    arguments.get("minutes", 0),
                    arguments.get("seconds", 0)
                )
                
                delta_str = []
                if result['delta']['hours']:
                    delta_str.append(f"{result['delta']['hours']} hours")
                if result['delta']['minutes']:
                    delta_str.append(f"{result['delta']['minutes']} minutes")
                if result['delta']['seconds']:
                    delta_str.append(f"{result['delta']['seconds']} seconds")
                
                response = f"""⏰ Future Time Calculation

Current time (UTC): {result['current_time_utc']}
Future time (UTC): {result['future_time_utc']}
Delta: {', '.join(delta_str) if delta_str else '0 seconds'}
Total seconds: {result['delta']['total_seconds']}
"""
                return [TextContent(type="text", text=response)]

            elif name == "calculate_past_time":
                result = calculate_past_time(
                    arguments.get("hours", 0),
                    arguments.get("minutes", 0),
                    arguments.get("seconds", 0)
                )
                
                delta_str = []
                if result['delta']['hours']:
                    delta_str.append(f"{result['delta']['hours']} hours")
                if result['delta']['minutes']:
                    delta_str.append(f"{result['delta']['minutes']} minutes")
                if result['delta']['seconds']:
                    delta_str.append(f"{result['delta']['seconds']} seconds")
                
                response = f"""⏮️ Past Time Calculation

Current time (UTC): {result['current_time_utc']}
Past time (UTC): {result['past_time_utc']}
Delta: {', '.join(delta_str) if delta_str else '0 seconds'}
Total seconds: {result['delta']['total_seconds']}
"""
                return [TextContent(type="text", text=response)]

            elif name == "time_difference":
                result = time_difference(
                    arguments["start_time"],
                    arguments["end_time"]
                )
                
                if not result.get("success"):
                    return [TextContent(type="text", text=f"❌ Error: {result.get('message', result.get('error', 'Unknown error'))}")]
                
                response = f"""⏱️ Time Difference

Start time: {result['start_time']}
End time: {result['end_time']}
Difference: {result['human_readable']}
Details:
  - Total seconds: {result['difference']['total_seconds']}
  - Days: {result['difference']['days']}
  - Hours: {result['difference']['hours']}
  - Minutes: {result['difference']['minutes']}
  - Seconds: {result['difference']['seconds']}
"""
                return [TextContent(type="text", text=response)]

            elif name == "get_calendar_info":
                result = get_calendar_info(arguments.get("date"))
                
                if not result.get("success"):
                    return [TextContent(type="text", text=f"❌ Error: {result.get('message', result.get('error', 'Unknown error'))}")]
                
                response = f"""📅 Calendar Information

Date (UTC): {result['date_utc']}
Year: {result['year']} {'(Leap year)' if result['is_leap_year'] else ''}
Month: {result['month']} ({result['month_name']})
Day: {result['day']}
Weekday: {result['weekday_name']}
Days in month: {result['days_in_month']}
Day of year: {result['day_of_year']}
Week number: {result['week_number']}
"""
                return [TextContent(type="text", text=response)]

            elif name == "format_time":
                result = format_time(
                    arguments["datetime_str"],
                    arguments.get("format_type", "iso8601")
                )
                
                if not result.get("success"):
                    return [TextContent(type="text", text=f"❌ Error: {result.get('message', result.get('error', 'Unknown error'))}")]
                
                response = f"""📝 Time Formatting

Original: {result['original']}
ISO 8601: {result['iso8601']}
Unix timestamp: {result['unix_timestamp']}
"""
                
                if result.get("rfc2822"):
                    response += f"RFC 2822: {result['rfc2822']}\n"
                if result.get("human_readable"):
                    response += f"Human readable: {result['human_readable']}\n"
                if result.get("date_only"):
                    response += f"Date only: {result['date_only']}\n"
                if result.get("time_only"):
                    response += f"Time only: {result['time_only']}\n"
                
                return [TextContent(type="text", text=response)]

            else:
                return [TextContent(type="text", text=f"❌ Unknown tool: {name}")]

        except Exception as e:
            logger.error(f"Error calling tool {name}: {e}", exc_info=True)
            return [TextContent(type="text", text=f"❌ Error: {str(e)}")]


async def main():
    """Run MCP server"""
    if not app:
        logger.error("MCP SDK not available")
        return

    logger.info("🕐 Time Server MCP starting...")

    from mcp.server.stdio import stdio_server

    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())

