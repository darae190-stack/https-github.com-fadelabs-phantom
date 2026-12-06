# MTQ Super Studio V2 — deployment starter

Target: 8 vCPUs, 32 GiB RAM, 256 GiB OS disk (Azure Standard_D8as_v5). This is a planning target, not a provisioned VM.

## Start here
1. Sign in to Azure CLI using `az login --use-device-code` on a trusted computer.
2. Run `./azure-preflight.ps1` in PowerShell. This is read-only and creates no cloud resources.
3. In the Azure portal, verify remaining promotional credits, expiry, and that the subscription spending limit is enabled. Never remove the spending limit or upgrade to pay-as-you-go for this project. Estimate all compute, disk, network and licensing costs before deploying.
4. If the target SKU or quota is unavailable, evaluate a smaller VM instead. No resources are deployed automatically.
5. After explicit approval and verification of cost controls, validate the VM template in a new dedicated resource group. The template is intentionally not executed by this repository.

## Access and migration
The template does not expose RDP or assign a public IP. Arrange authenticated private connectivity and outbound connectivity before deployment (these can incur additional charges). Use an approved private VPN and enable remote access only for authorized accounts. Do not commit passwords, tokens, private device IDs or connection URLs. Windows Server may not be supported by all desktop DAWs. Check vendor compatibility before installing software.

Keep the old workstation unchanged until files are backed up and the replacement is tested. Deallocate the new VM when idle; disks and other resources can still consume credits. Back up before the trial expires. A credit-funded VM is not permanently free.

## Audio
The separate audio script performs a conservative gain-only peak adjustment for a recording-ready beat, not full mastering. It requires Python 3 and FFmpeg. It creates a new 24-bit WAV and never overwrites an existing file.

```
python vocal_ready.py input.wav output.wav
```

## References
- https://learn.microsoft.com/en-us/azure/billing/billing-spending-limit
- https://learn.microsoft.com/en-us/cli/azure/vm
