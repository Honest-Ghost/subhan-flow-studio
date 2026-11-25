@echo off
rem Start a Flow Studio for one Google account. Usage: tools\start_flow_studio.cmd A|B|C|D   (default A)
rem A: port 8787, home %USERPROFILE%\.flow-mcp      (the default Flow Studio folder)
rem B: port 8788, home %USERPROFILE%\.flow-mcp-B  C: 8789 / .flow-mcp-C   D: 8790 / .flow-mcp-D
rem Each account has its OWN home folder, Chrome profile, queue and CDP port, so they can run side by side.
rem After it starts: in the new Chrome window sign in BY HAND (never give Claude your password), open the Flow project
rem "Subhan: The Ghost Return" and leave it open with the left menu showing.
setlocal
set ACC=%1
if "%ACC%"=="" set ACC=A
if /I "%ACC%"=="A" (set FLOW_MCP_PORT=8787& set FLOW_MCP_CDP_PORT=9333& set FLOW_MCP_HOME=%USERPROFILE%\.flow-mcp)
if /I "%ACC%"=="B" (set FLOW_MCP_PORT=8788& set FLOW_MCP_CDP_PORT=9334& set FLOW_MCP_HOME=%USERPROFILE%\.flow-mcp-B)
if /I "%ACC%"=="C" (set FLOW_MCP_PORT=8789& set FLOW_MCP_CDP_PORT=9335& set FLOW_MCP_HOME=%USERPROFILE%\.flow-mcp-C)
if /I "%ACC%"=="D" (set FLOW_MCP_PORT=8790& set FLOW_MCP_CDP_PORT=9336& set FLOW_MCP_HOME=%USERPROFILE%\.flow-mcp-D)
if not exist "%FLOW_MCP_HOME%" mkdir "%FLOW_MCP_HOME%"
if not exist "%FLOW_MCP_HOME%\characters.json" copy "%~dp0..\config\characters.json" "%FLOW_MCP_HOME%\characters.json"
cd /d "%~dp0..\flow-mcp"
if not exist node_modules call npm install
if not exist dist call npm run build
echo Account %ACC%: Studio http://127.0.0.1:%FLOW_MCP_PORT%  home %FLOW_MCP_HOME%
node dist\studio.js
pause
