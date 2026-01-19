# vLLM Router POC

## Steps to run vLLM Router

### Prerequisite

clone the vLLM router repo

```
git clone https://github.com/vllm-project/router.git
cd router
```

Install Rust

```
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source $HOME/.cargo/env
rustc --version
cargo --version
```

Set up Python environment

```
python3 -m venv vrouter-env
source vrouter-env/bin/activate
pip install --upgrade pip setuptools wheel
```

Build Rust binary

```
cargo build --release
```

Move the executable binary

```
chmod +x ./target/release/vllm-router
sudo mv ./target/release/vllm-router /usr/local/bin/
vllm-router --help
```

### Run the router

Start a couple of mocked backend servers, that responds like an OpenAI/vLLM server.

First, set up a virtual environment and install dependencies:

```
python3 -m venv vrouter-env
source vrouter-env/bin/activate
pip install -r requirements.txt
```

Then start the mock vLLM servers:

```
uvicorn mock_vllm:app --port 9001
uvicorn mock_vllm:app --port 9002
```

Run vLLM router pointing to these

```
vllm-router \
  --host 127.0.0.1 \
  --port 8000 \
  --worker-urls http://127.0.0.1:9001 http://127.0.0.1:9002 \
  --policy round_robin \
  --log-level debug
```

### Verification

Verify the routing functionality by making below request to vLLM router, which routes request to backend (mocked) vLLM.

```
curl -vv http://127.0.0.1:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
        "model": "demo-model",
        "messages": [{"role":"user","content":"Hi"}]
      }'
```