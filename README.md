# MCP Time Server

MCP Server providing real-time temporal information to AI agents using UTC and ISO 8601 standards.

## Overview

This server gives AI agents access to accurate time information, allowing them to answer questions like:
- "What time is it now?"
- "What time will it be in 2 hours?"
- "What time was it 30 minutes ago?"
- "How many days are in this month?"

## Standards

- **UTC (Coordinated Universal Time)**: Universal time reference used for all time operations
- **ISO 8601**: Standardized format for dates and times (e.g., `2025-01-15T14:30:00Z`)
- **Real-time data only**: No simulated or fake data - only actual system time

## Available Tools

### 1. `get_current_time`

Get the current time in UTC (ISO 8601 format).

**Parameters:** None

**Returns:**
```json
{
  "current_time_utc": "2025-01-15T14:30:00.123456+00:00",
  "timestamp": 1736947800.123456,
  "timezone": "UTC",
  "format": "ISO 8601"
}
```

**Example:**
```python
# Tool call
get_current_time()

# Response
🕐 Current Time (UTC)
Time: 2025-01-15T14:30:00.123456+00:00
Timestamp: 1736947800.123456
Timezone: UTC
Format: ISO 8601
```

### 2. `calculate_future_time`

Calculate a future time from the current time by adding hours, minutes, and/or seconds.

**Parameters:**
- `hours` (integer, optional): Number of hours to add (default: 0)
- `minutes` (integer, optional): Number of minutes to add (default: 0)
- `seconds` (integer, optional): Number of seconds to add (default: 0)

**Returns:**
```json
{
  "current_time_utc": "2025-01-15T14:30:00+00:00",
  "future_time_utc": "2025-01-15T16:30:00+00:00",
  "delta": {
    "hours": 2,
    "minutes": 0,
    "seconds": 0,
    "total_seconds": 7200
  }
}
```

**Example:**
```python
# Tool call
calculate_future_time(hours=2, minutes=30)

# Response
⏰ Future Time Calculation
Current time (UTC): 2025-01-15T14:30:00+00:00
Future time (UTC): 2025-01-15T17:00:00+00:00
Delta: 2 hours, 30 minutes
Total seconds: 9000
```

### 3. `calculate_past_time`

Calculate a past time from the current time by subtracting hours, minutes, and/or seconds.

**Parameters:**
- `hours` (integer, optional): Number of hours to subtract (default: 0)
- `minutes` (integer, optional): Number of minutes to subtract (default: 0)
- `seconds` (integer, optional): Number of seconds to subtract (default: 0)

**Returns:**
```json
{
  "current_time_utc": "2025-01-15T14:30:00+00:00",
  "past_time_utc": "2025-01-15T12:30:00+00:00",
  "delta": {
    "hours": 2,
    "minutes": 0,
    "seconds": 0,
    "total_seconds": 7200
  }
}
```

**Example:**
```python
# Tool call
calculate_past_time(hours=2)

# Response
⏮️ Past Time Calculation
Current time (UTC): 2025-01-15T14:30:00+00:00
Past time (UTC): 2025-01-15T12:30:00+00:00
Delta: 2 hours
Total seconds: 7200
```

### 4. `time_difference`

Calculate the time difference between two ISO 8601 timestamps.

**Parameters:**
- `start_time` (string, required): Start time in ISO 8601 format
- `end_time` (string, required): End time in ISO 8601 format

**Returns:**
```json
{
  "start_time": "2025-01-15T14:30:00+00:00",
  "end_time": "2025-01-15T16:45:00+00:00",
  "difference": {
    "total_seconds": 8100,
    "days": 0,
    "hours": 2,
    "minutes": 15,
    "seconds": 0,
    "is_negative": false
  },
  "human_readable": "0 days, 2 hours, 15 minutes, 0 seconds"
}
```

**Example:**
```python
# Tool call
time_difference(
  start_time="2025-01-15T14:30:00Z",
  end_time="2025-01-15T16:45:00Z"
)

# Response
⏱️ Time Difference
Start time: 2025-01-15T14:30:00+00:00
End time: 2025-01-15T16:45:00+00:00
Difference: 0 days, 2 hours, 15 minutes, 0 seconds
Details:
  - Total seconds: 8100
  - Days: 0
  - Hours: 2
  - Minutes: 15
  - Seconds: 0
```

### 5. `get_calendar_info`

Get calendar information for a specific date (day of week, days in month, etc.).

**Parameters:**
- `date` (string, optional): Date in ISO 8601 format (defaults to today). Can be just date (YYYY-MM-DD) or full datetime.

**Returns:**
```json
{
  "date_utc": "2025-01-15T00:00:00+00:00",
  "year": 2025,
  "month": 1,
  "month_name": "January",
  "day": 15,
  "weekday": 2,
  "weekday_name": "Wednesday",
  "days_in_month": 31,
  "day_of_year": 15,
  "week_number": 3,
  "is_leap_year": false
}
```

**Example:**
```python
# Tool call
get_calendar_info(date="2025-01-15")

# Response
📅 Calendar Information
Date (UTC): 2025-01-15T00:00:00+00:00
Year: 2025
Month: 1 (January)
Day: 15
Weekday: Wednesday
Days in month: 31
Day of year: 15
Week number: 3
```

### 6. `format_time`

Format a datetime string according to different formats.

**Parameters:**
- `datetime_str` (string, required): Datetime in ISO 8601 format
- `format_type` (string, optional): Format type - one of: `iso8601`, `rfc2822`, `human_readable`, `date_only`, `time_only` (default: `iso8601`)

**Returns:**
```json
{
  "original": "2025-01-15T14:30:00Z",
  "iso8601": "2025-01-15T14:30:00+00:00",
  "unix_timestamp": 1736947800,
  "human_readable": "Wednesday, January 15, 2025 at 14:30:00 UTC",
  "format_type": "human_readable"
}
```

**Example:**
```python
# Tool call
format_time(
  datetime_str="2025-01-15T14:30:00Z",
  format_type="human_readable"
)

# Response
📝 Time Formatting
Original: 2025-01-15T14:30:00Z
ISO 8601: 2025-01-15T14:30:00+00:00
Unix timestamp: 1736947800
Human readable: Wednesday, January 15, 2025 at 14:30:00 UTC
```

## Installation

The server is automatically registered in the MCP registry. No additional installation steps are required.

## Usage

The server can be used by AI agents through the MCP protocol. It's registered with the ID `time-server` in the MCP registry.

### Testing

You can test the server directly:

```bash
python /apps/aj7/app/mcp-time-server/time_server.py
```

## ISO 8601 Format

All timestamps use ISO 8601 format:
- Full datetime: `2025-01-15T14:30:00Z` or `2025-01-15T14:30:00+00:00`
- Date only: `2025-01-15`
- Time with timezone: `14:30:00+00:00`

The `Z` suffix indicates UTC timezone (equivalent to `+00:00`).

## Error Handling

All tools return a `success` field indicating whether the operation succeeded. On error, the response includes:
- `success: false`
- `error`: Error message
- `message`: Human-readable error description

## Notes

- All times are in UTC to ensure consistency across different timezones
- The server uses the system's real-time clock - no simulated or fake data
- All calculations are based on actual datetime operations
- The server follows the "No fake, no fallback, que du réel" principle

---

## Support

If you find this project useful and would like to support its development, you can buy me a coffee:

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-support-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/xavdp)
