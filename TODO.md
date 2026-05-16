# Fix Overload Calculation for Full Year
Breakdown of approved plan into logical steps. Progress tracked here.

## Plan Summary
**ovrld**: Change from sum(n_overloaded edges/step) to sum(max(0, current_load - max_load)) across all edges/step = total excess MW-hours.

## Steps
### 1. Edit rl_bridge.h
- [ ] Add `float total_overload = 0.f;` to StepResult struct
- [ ] In execute_step(), after util loop: `r.total_overload = 0.f; for(all edges) if(current_load > max_load) r.total_overload += (current_load - max_load);`
- [ ] Add to reply: `reply["info"]["total_overload"] = out_result.total_overload;`

### 2. Recompile C++
- [ ] `cd PRML_project && g++ -std=c++17 -lraylib -lzmq simulator.cpp -o powergrid_rl.exe`

### 3. Edit train_dqn.py
- [ ] Add `ep_total_overload = 0.0`
- [ ] `ep_total_overload += info.get("total_overload", 0.0)`
- [ ] Log `ovrld={ep_total_overload:.1f}` instead of int ep_overloads

### 4. Test
- [ ] Run training 1 episode, verify ovrld is float >27 (e.g. thousands)

### 5. Complete
- [ ] attempt_completion

**Current: Ready to implement step-by-step.**
