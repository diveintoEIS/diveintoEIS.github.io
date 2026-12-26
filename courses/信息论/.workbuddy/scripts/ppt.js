const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const dir = 'd:/Desktop/Desktop/课内课程/大三上学期/信息论';
// use unzip via tar? Use PowerShell Expand-Archive approach instead: read pptx via node zlib not trivial.
// We'll use PowerShell to extract text with System.IO.Compression in separate step.
