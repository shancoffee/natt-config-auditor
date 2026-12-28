# Sprint Notes

Sprint: December 14 to 28, 2026
Board: NATT Sprint (GitHub Projects)
Communication: group chat and Webex space

## December 14: Project Kickoff
- Topic assigned: Automated Network Configuration Auditor
- Roles set: Cristian (Scrum Leader / Lead Developer), Robert (Network Engineer), Jouie (QA / Test Engineer), Sean (Documentation Specialist)
- Project plan, objectives, and five project parts written in the shared Google Doc

## December 21: Sprint Planning
- Sprint schedule shared in the group chat
- Blocker: the CSR1000v image is instructor-provided
- Decision: use a Cisco DevNet sandbox instead; reserved the Catalyst 9300 (the Catalyst 8000v was at capacity)
- Members asked to send their GitHub usernames

## December 26: Core Development
- VPN connected using OpenConnect (Cisco Secure Client needs a support contract)
- NETCONF retrieval, compare logic, baseline, and Webex alerts completed
- All 3 test scenarios passed on the live switch
- GitHub repository created with a protected main branch; PR #1 (unit tests) and PR #2 (Jenkins pipeline) merged
- Jenkins set up in Docker; fixed a startup error (EPERM) with a security option
- Robert's architecture diagram reviewed and revised
- Video parts assigned to each member

## December 27 to 28: Testing, Video, and Documentation
- First sandbox reservation expired; a new one was reserved with the same device address
- Jenkins build #2 failed (DNS issue under the VPN), fixed; builds #3 and #4 passed
- Live demo recorded; members recorded their video parts
- Documentation sections drafted, reviewed, and revised
- Backlog created as GitHub issues on the NATT Sprint board

## Blockers and How They Were Solved
| Blocker | Solution |
|---|---|
| CSR1000v image not available | Used a DevNet Catalyst 9300 sandbox |
| Cisco Secure Client requires a contract | Used OpenConnect |
| NETCONF filter rejected | Passed the filter as a ("subtree", xml) tuple |
| Jenkins failed to start in Docker | Ran it with seccomp=unconfined |
| Jenkins could not reach GitHub under the VPN | Set the container DNS to 8.8.8.8 |
| Sandbox reservation expired | Reserved a new one with the same device address |
