import os

import ray
from ray import tune
from ray.rllib.algorithms import DQNConfig
from ray.rllib.core.rl_module.default_model_config import DefaultModelConfig
from ray.tune import Tuner, TuneConfig

from TestEnv import TestEnv


def main():
    ray.init(
        runtime_env={
            "env_vars": {
                "CUDA_VISIBLE_DEVICES": "0",
            }
        },
        ignore_reinit_error=True)

    tune.register_env("TestEnv", lambda config: TestEnv())

    model_configuration = DefaultModelConfig(
            conv_filters=[
                (32, (11, 11), 4),
                (64, (5, 5), 2),
                (32, (3, 3), 1),
                (64, (3, 3), 1),
                (128, (5, 5), 1),
                (128, (3, 3), 1),
            ],
            conv_activation="relu",
            fcnet_hiddens=[256, 256],
            head_fcnet_hiddens=[128],
        )

    replay_buffer_configuration = {
        "type": "PrioritizedEpisodeReplayBuffer",
        "capacity": 100_000,
        "alpha": 1.0,
        "beta": 0.9,
        "gamma": 0.99,
    }

    algorithm_configuration = (
        DQNConfig()
        .environment("TestEnv")
        .api_stack(
            enable_rl_module_and_learner=True,
            enable_env_runner_and_connector_v2=True,
        )
        .env_runners(num_env_runners=max(os.cpu_count() - 4 if os.cpu_count() else 0, 4), num_envs_per_env_runner=10, num_cpus_per_env_runner=1, num_gpus_per_env_runner=0)
        .framework("torch")
        .learners(num_learners=1, num_gpus_per_learner=1)
        .resources(num_gpus=1)
        .rl_module(model_config=model_configuration)
        .training(
            target_network_update_freq=32768,
            replay_buffer_config=replay_buffer_configuration,
            lr=[[0, 2.5e-4], [2_000_000, 1.0e-4]],
            epsilon=[[0, 1.0], [500_000, 0.01]],
            adam_epsilon=1e-8,
            grad_clip=40,
            num_steps_sampled_before_learning_starts=100_000,
            tau=1.0,
            num_atoms=51,
            v_min=-10.0,
            v_max=10.0,
            sigma0=0.25,
            n_step=3,
            training_intensity=8,
            td_error_loss_fn="huber",
            categorical_distribution_temperature=1.0,
        )
    )

    tuner = Tuner(
        algorithm_configuration.algo_class,
        param_space=algorithm_configuration.to_dict(),
        tune_config=TuneConfig(reuse_actors=True))

    tuner.fit()

if __name__ == "__main__":
    main()
