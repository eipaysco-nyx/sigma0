# ⊘ Σ-0

$$\texttt{python3}\geq3.8\;\wedge\;\texttt{OpenSSH}\geq8.2$$

```
SHA256:QdjXrBdE+2Sxs5xcquP0I216SuPX2GQR4u4cU2IK2VA
```

```bash
curl -s https://github.com/eipaysco-nyx.keys | ssh-keygen -lf -
```

```bash
mkdir -p ~/.config/sigma0 && echo 'SHA256:QdjXrBdE+2Sxs5xcquP0I216SuPX2GQR4u4cU2IK2VA' > ~/.config/sigma0/pin
```

```bash
python3 s0_seal.py verify
```

$$V=\texttt{S0-SEAL OK}\Rightarrow\top\qquad V\neq\texttt{S0-SEAL OK}\Rightarrow\oslash$$
