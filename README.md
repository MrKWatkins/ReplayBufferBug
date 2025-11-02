# PrioritizedEpisodeReplayBuffer Bug

Reproduction for the PR at https://github.com/ray-project/ray/pull/60065. This is based on my experiment with a custom env.
I've added a TestEnv to this repo that has the same observation shape as my custom env.

Machine setup:

* OS: Arch Linux x86_64
* Host: Amd Wrx90
* Kernel: 6.17.5-arch1-1
* Shell: bash 5.3.3
* DE: Plasma 6.5.1
* WM: kwin
* Terminal: konsole
* CPU: AMD Ryzen Threadripper PRO 7995WX s (192) @ 5.391GHz
* GPU: NVIDIA GeForce RTX 5090
* Memory: 38493MiB / 515222MiB

Capacity is set to 100_000; it trains for a while no problem with this size.

### ValueError: 0 is not in list

Change the capacity of the buffer to 10_000, and we immediately get this error:

```
(DQN pid=38170) Trainable.setup took 14.203 seconds. If your trainable is slow to initialize, consider setting reuse_actors=True to reduce actor creation overheads.
(DQN pid=38170) Install gputil for GPU system monitoring.
(_WrappedExecutable pid=50665) DeprecationWarning: `RLModule(config=[RLModuleConfig object])` has been deprecated. Use `RLModule(observation_space=.., action_space=.., inference_only=.., model_config=.., catalog_class=..)` instead. This will raise an error in the future! [repeated 54x across cluster]
2026-01-19 19:19:37,126 ERROR tune_controller.py:1331 -- Trial task failed for trial DQN_TestEnv_bd301_00000
Traceback (most recent call last):
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/air/execution/_internal/event_manager.py", line 110, in resolve_future
    result = ray.get(future)
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/_private/auto_init_hook.py", line 22, in auto_init_wrapper
    return fn(*args, **kwargs)
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/_private/client_mode_hook.py", line 104, in wrapper
    return func(*args, **kwargs)
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/_private/worker.py", line 2967, in get
    values, debugger_breakpoint = worker.get_objects(
                                  ~~~~~~~~~~~~~~~~~~^
        object_refs, timeout=timeout, _tensor_transport=_tensor_transport
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/_private/worker.py", line 1015, in get_objects
    raise value.as_instanceof_cause()
ray.exceptions.RayTaskError(ValueError): ray::DQN.train() (pid=38170, ip=192.168.1.100, actor_id=3e8f318b18a5564791c676dc01000000, repr=DQN(env=TestEnv; env-runners=188; learners=1; multi-agent=False))
  File "/tmp/ray/session_2026-01-19_19-19-09_966051_25156/runtime_resources/working_dir_files/_ray_pkg_3d876aa7581594cf/.venv/lib/python3.13/site-packages/ray/tune/trainable/trainable.py", line 331, in train
    raise skipped from exception_cause(skipped)
  File "/tmp/ray/session_2026-01-19_19-19-09_966051_25156/runtime_resources/working_dir_files/_ray_pkg_3d876aa7581594cf/.venv/lib/python3.13/site-packages/ray/tune/trainable/trainable.py", line 328, in train
    result = self.step()
  File "/tmp/ray/session_2026-01-19_19-19-09_966051_25156/runtime_resources/working_dir_files/_ray_pkg_3d876aa7581594cf/.venv/lib/python3.13/site-packages/ray/rllib/algorithms/algorithm.py", line 1242, in step
    train_results, train_iter_ctx = self._run_one_training_iteration()
                                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/tmp/ray/session_2026-01-19_19-19-09_966051_25156/runtime_resources/working_dir_files/_ray_pkg_3d876aa7581594cf/.venv/lib/python3.13/site-packages/ray/rllib/algorithms/algorithm.py", line 3666, in _run_one_training_iteration
    training_step_return_value = self.training_step()
  File "/tmp/ray/session_2026-01-19_19-19-09_966051_25156/runtime_resources/working_dir_files/_ray_pkg_3d876aa7581594cf/.venv/lib/python3.13/site-packages/ray/rllib/algorithms/dqn/dqn.py", line 646, in training_step
    return self._training_step_new_api_stack()
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/tmp/ray/session_2026-01-19_19-19-09_966051_25156/runtime_resources/working_dir_files/_ray_pkg_3d876aa7581594cf/.venv/lib/python3.13/site-packages/ray/rllib/algorithms/dqn/dqn.py", line 668, in _training_step_new_api_stack
    self.local_replay_buffer.add(episodes)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/tmp/ray/session_2026-01-19_19-19-09_966051_25156/runtime_resources/working_dir_files/_ray_pkg_3d876aa7581594cf/.venv/lib/python3.13/site-packages/ray/rllib/utils/replay_buffers/prioritized_episode_buffer.py", line 257, in add
    episodes[new_episode_ids.index(eps_evicted_idxs[-1])]
             ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
ValueError: 0 is not in list

Trial DQN_TestEnv_bd301_00000 errored after 1 iterations at 2026-01-19 19:19:37. Total running time: 23s
```

### IndexError: pop from an empty deque

Change the capacity of the buffer to 1_000, and we immediately get a different error:

```
(DQN pid=366575) Trainable.setup took 18.484 seconds. If your trainable is slow to initialize, consider setting reuse_actors=True to reduce actor creation overheads.
(DQN pid=366575) Install gputil for GPU system monitoring.
(_WrappedExecutable pid=402815) DeprecationWarning: `RLModule(config=[RLModuleConfig object])` has been deprecated. Use `RLModule(observation_space=.., action_space=.., inference_only=.., model_config=.., catalog_class=..)` instead. This will raise an error in the future! [repeated 38x across cluster]
2026-01-19 19:25:47,916	ERROR tune_controller.py:1331 -- Trial task failed for trial DQN_TestEnv_9b65b_00000
Traceback (most recent call last):
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/air/execution/_internal/event_manager.py", line 110, in resolve_future
    result = ray.get(future)
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/_private/auto_init_hook.py", line 22, in auto_init_wrapper
    return fn(*args, **kwargs)
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/_private/client_mode_hook.py", line 104, in wrapper
    return func(*args, **kwargs)
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/_private/worker.py", line 2967, in get
    values, debugger_breakpoint = worker.get_objects(
                                  ~~~~~~~~~~~~~~~~~~^
        object_refs, timeout=timeout, _tensor_transport=_tensor_transport
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/_private/worker.py", line 1015, in get_objects
    raise value.as_instanceof_cause()
ray.exceptions.RayTaskError(IndexError): ray::DQN.train() (pid=366575, ip=192.168.1.100, actor_id=f471737cbdc92f12867ab7a501000000, repr=DQN(env=TestEnv; env-runners=188; learners=1; multi-agent=False))
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/tune/trainable/trainable.py", line 331, in train
    raise skipped from exception_cause(skipped)
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/tune/trainable/trainable.py", line 328, in train
    result = self.step()
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/rllib/algorithms/algorithm.py", line 1242, in step
    train_results, train_iter_ctx = self._run_one_training_iteration()
                                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/rllib/algorithms/algorithm.py", line 3666, in _run_one_training_iteration
    training_step_return_value = self.training_step()
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/rllib/algorithms/dqn/dqn.py", line 646, in training_step
    return self._training_step_new_api_stack()
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/rllib/algorithms/dqn/dqn.py", line 668, in _training_step_new_api_stack
    self.local_replay_buffer.add(episodes)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/mnt/Development/ReplayBufferBug/.venv/lib/python3.13/site-packages/ray/rllib/utils/replay_buffers/prioritized_episode_buffer.py", line 237, in add
    eps_evicted.append(self.episodes.popleft())
                       ~~~~~~~~~~~~~~~~~~~~~^^
IndexError: pop from an empty deque
2026-01-19 19:25:47,925	INFO tune.py:1009 -- Wrote the latest version of all result files and experiment state to '/home/mrkwatkins/ray_results/DQN_2026-01-19_19-25-26' in 0.0019s.

Trial DQN_TestEnv_9b65b_00000 errored after 0 iterations at 2026-01-19 19:25:47. Total running time: 21s
Error file: /tmp/ray/session_2026-01-19_19-25-20_803204_340575/artifacts/2026-01-19_19-25-26/DQN_2026-01-19_19-25-26/driver_artifacts/DQN_TestEnv_9b65b_00000_0_2026-01-19_19-25-26/error.txt

Trial status: 1 ERROR
Current time: 2026-01-19 19:25:47. Total running time: 21s
```