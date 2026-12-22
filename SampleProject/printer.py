#!/usr/bin/env python3
import json
import os
import subprocess
import sys
import threading


def find_codelldb():
  # Checks environment override, then scans typical VS Code extensions directory
  if 'CODELLDB_PATH' in os.environ:
    return os.environ['CODELLDB_PATH']

  import glob

  matches = glob.glob(
      os.path.expanduser(
          '~/.vscode/extensions/vadimcn.vscode-lldb-*/adapter/codelldb'
      )
  )
  if matches:
    return sorted(matches)[-1]
  raise FileNotFoundError('Could not locate CodeLLDB adapter binary.')


def read_message(stream):
  content_len = -1
  while True:
    line = stream.readline()
    if not line:
      return None
    line_str = line.decode('latin1')
    if line_str.startswith('Content-Length:'):
      content_len = int(line_str.split(':')[1].strip())
    elif line_str in ('\r\n', '\n'):
      if content_len >= 0:
        break
  body = stream.read(content_len)
  return json.loads(body.decode('utf-8'))


def send_message(stream, obj):
  payload = json.dumps(obj).encode('utf-8')
  header = f'Content-Length: {len(payload)}\r\n\r\n'.encode('latin1')
  stream.write(header + payload)
  stream.flush()


def main():
  adapter_bin = find_codelldb()
  proc = subprocess.Popen(
      [adapter_bin] + sys.argv[1:],
      stdin=subprocess.PIPE,
      stdout=subprocess.PIPE,
      stderr=sys.stderr,
      bufsize=0,
  )

  global_ref_ids = set()

  # Thread 1: Forward client (VS Code) -> adapter (CodeLLDB)
  def client_to_adapter():
    stdin = sys.stdin.buffer
    while True:
      msg = read_message(stdin)
      if msg is None:
        break
      send_message(proc.stdin, msg)
    proc.stdin.close()

  threading.Thread(target=client_to_adapter, daemon=True).start()

  # Thread 2: Intercept & Filter adapter (CodeLLDB) -> client (VS Code)
  stdout = proc.stdout
  out_stream = sys.stdout.buffer

  while True:
    msg = read_message(stdout)
    if msg is None:
      break

    # Track which variablesReference belongs to the "Globals" or "Statics" scope
    if msg.get('command') == 'scopes' and msg.get('body', {}).get('scopes'):
      for s in msg['body']['scopes']:
        if s.get('name') in ('Globals', 'Statics'):
          global_ref_ids.add(s.get('variablesReference'))

    # Intercept variables response for the Globals scope
    if msg.get('command') == 'variables' and msg.get('success'):
      body = msg.get('body', {})
      variables = body.get('variables', [])

      # Filter out all std, gnu, internal compiler symbols, and mangled identifiers
      clean_vars = [
          v
          for v in variables
          if not v['name'].startswith(
              ('std::', '__', '_Z', 'allocator', 'decltype', 'typeinfo')
          )
      ]

      body['variables'] = clean_vars

    send_message(out_stream, msg)


if __name__ == '__main__':
  main()