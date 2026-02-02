from uav_model import UAV, UAVState, UAVType
from uav_swarm import UAVSwarm
from attack_model import AttackModel
from config import config
import matplotlib.pyplot as plt
import matplotlib.lines as mlines
import numpy as np
from typing import List, Dict, Tuple
import pandas as pd
from scipy import stats
import pickle
import os

plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
plt.rcParams['mathtext.fontset'] = 'stix'
plt.rcParams['font.size'] = 17


def save_results(all_results: Dict, all_time_series: Dict, filename: str = 'monte_carlo_results.pkl'):
    data = {
        'all_results': all_results,
        'all_time_series': all_time_series
    }
    with open(filename, 'wb') as f:
        pickle.dump(data, f)
    print(f"\n仿真结果已保存至: {filename}")


def load_results(filename: str = 'monte_carlo_results.pkl'):
    if not os.path.exists(filename):
        return None, None
    with open(filename, 'rb') as f:
        data = pickle.load(f)
    return data['all_results'], data['all_time_series']


def create_uav_types():
    type_a = UAVType("Type_A")
    type_b = UAVType("Type_B")
    type_c = UAVType("Type_C")
    return [type_a, type_b, type_c]


def create_baseline_swarm(uav_types: List[UAVType]) -> UAVSwarm:
    swarm = UAVSwarm(
        swarm_name="Baseline",
        max_running=24,
        cleaning_time=config.cleaning_time,
        detection_probability=config.detection_probability,
        has_dynamic_cleaning=False
    )
    for i in range(24):
        swarm.create_uav(uav_types[0], initial_state=UAVState.RUNNING)
    return swarm


def create_dhr_swarm(uav_types: List[UAVType], has_scheduling: bool = False) -> UAVSwarm:
    swarm = UAVSwarm(
        swarm_name="DHR",
        max_running=18,
        cleaning_time=config.cleaning_time,
        detection_probability=config.detection_probability,
        has_dynamic_cleaning=True,
        has_periodic_scheduling=has_scheduling,
        scheduling_interval=config.scheduling_interval,
        scheduling_replacement_ratio=0.5
    )
    for i in range(6):
        swarm.create_uav(uav_types[0], initial_state=UAVState.RUNNING)
    for i in range(6):
        swarm.create_uav(uav_types[1], initial_state=UAVState.RUNNING)
    for i in range(6):
        swarm.create_uav(uav_types[2], initial_state=UAVState.RUNNING)
    for i in range(2):
        swarm.create_uav(uav_types[0], initial_state=UAVState.STANDBY)
    for i in range(2):
        swarm.create_uav(uav_types[1], initial_state=UAVState.STANDBY)
    for i in range(2):
        swarm.create_uav(uav_types[2], initial_state=UAVState.STANDBY)
    return swarm


def create_hr_swarm(uav_types: List[UAVType]) -> UAVSwarm:
    swarm = UAVSwarm(
        swarm_name="HR",
        max_running=18,
        cleaning_time=config.cleaning_time,
        detection_probability=config.detection_probability,
        has_dynamic_cleaning=False
    )
    for i in range(6):
        swarm.create_uav(uav_types[0], initial_state=UAVState.RUNNING)
    for i in range(6):
        swarm.create_uav(uav_types[1], initial_state=UAVState.RUNNING)
    for i in range(6):
        swarm.create_uav(uav_types[2], initial_state=UAVState.RUNNING)
    for i in range(2):
        swarm.create_uav(uav_types[0], initial_state=UAVState.STANDBY)
    for i in range(2):
        swarm.create_uav(uav_types[1], initial_state=UAVState.STANDBY)
    for i in range(2):
        swarm.create_uav(uav_types[2], initial_state=UAVState.STANDBY)
    return swarm


def create_dr_swarm(uav_types: List[UAVType], has_scheduling: bool = False) -> UAVSwarm:
    swarm = UAVSwarm(
        swarm_name="DR",
        max_running=18,
        cleaning_time=config.cleaning_time,
        detection_probability=config.detection_probability,
        has_dynamic_cleaning=True,
        has_periodic_scheduling=has_scheduling,
        scheduling_interval=config.scheduling_interval,
        scheduling_replacement_ratio=0.5
    )
    for i in range(18):
        swarm.create_uav(uav_types[0], initial_state=UAVState.RUNNING)
    for i in range(6):
        swarm.create_uav(uav_types[0], initial_state=UAVState.STANDBY)
    return swarm


def create_dh_swarm(uav_types: List[UAVType], has_scheduling: bool = False) -> UAVSwarm:
    swarm = UAVSwarm(
        swarm_name="DH",
        max_running=18,
        cleaning_time=config.cleaning_time,
        detection_probability=config.detection_probability,
        has_dynamic_cleaning=True,
        has_periodic_scheduling=has_scheduling,
        scheduling_interval=config.scheduling_interval,
        scheduling_replacement_ratio=0.5
    )
    for i in range(6):
        swarm.create_uav(uav_types[0], initial_state=UAVState.RUNNING)
    for i in range(6):
        swarm.create_uav(uav_types[1], initial_state=UAVState.RUNNING)
    for i in range(6):
        swarm.create_uav(uav_types[2], initial_state=UAVState.RUNNING)
    return swarm


def create_all_swarms(has_scheduling: bool = False) -> List[UAVSwarm]:
    uav_types = create_uav_types()
    swarms = []
    swarms.append(create_baseline_swarm(uav_types))
    swarms.append(create_dhr_swarm(uav_types, has_scheduling))
    swarms.append(create_hr_swarm(uav_types))
    swarms.append(create_dr_swarm(uav_types, has_scheduling))
    swarms.append(create_dh_swarm(uav_types, has_scheduling))
    return swarms


def setup_attack_model_scenario1(attack_model: AttackModel):
    attack_model.add_common_mode_attack(
        start_time=100,
        end_time=200,
        target_uav_types=["Type_A"],
        stealth_mode=False,
        success_probability=config.success_probability
    )


def setup_attack_model_scenario2(attack_model: AttackModel):
    attack_model.add_common_mode_attack(
        start_time=100,
        end_time=200,
        target_uav_types=["Type_A"],
        stealth_mode=False,
        success_probability=config.success_probability
    )
    attack_model.add_common_mode_attack(
        start_time=400,
        end_time=500,
        target_uav_types=["Type_A"],
        stealth_mode=False,
        success_probability=config.success_probability
    )
    attack_model.add_common_mode_attack(
        start_time=700,
        end_time=800,
        target_uav_types=["Type_A"],
        stealth_mode=False,
        success_probability=config.success_probability
    )


def setup_attack_model_scenario3(attack_model: AttackModel):
    attack_model.add_common_mode_attack(
        start_time=100,
        end_time=200,
        target_uav_types=["Type_A"],
        stealth_mode=False,
        success_probability=config.success_probability
    )
    attack_model.add_common_mode_attack(
        start_time=400,
        end_time=500,
        target_uav_types=["Type_B"],
        stealth_mode=False,
        success_probability=config.success_probability
    )
    attack_model.add_common_mode_attack(
        start_time=700,
        end_time=800,
        target_uav_types=["Type_C"],
        stealth_mode=False,
        success_probability=config.success_probability
    )


def setup_attack_model_scenario4(attack_model: AttackModel):
    attack_model.add_common_mode_attack(
        start_time=100,
        end_time=200,
        target_uav_types=["Type_A"],
        stealth_mode=True,
        success_probability=config.success_probability
    )
    attack_model.add_common_mode_attack(
        start_time=400,
        end_time=500,
        target_uav_types=["Type_A"],
        stealth_mode=True,
        success_probability=config.success_probability
    )
    attack_model.add_common_mode_attack(
        start_time=700,
        end_time=800,
        target_uav_types=["Type_A"],
        stealth_mode=True,
        success_probability=config.success_probability
    )


def setup_attack_model_scenario5(attack_model: AttackModel):
    attack_model.add_common_mode_attack(
        start_time=100,
        end_time=200,
        target_uav_types=["Type_A"],
        stealth_mode=True,
        success_probability=config.success_probability
    )
    attack_model.add_common_mode_attack(
        start_time=400,
        end_time=500,
        target_uav_types=["Type_B"],
        stealth_mode=True,
        success_probability=config.success_probability
    )
    attack_model.add_common_mode_attack(
        start_time=700,
        end_time=800,
        target_uav_types=["Type_C"],
        stealth_mode=True,
        success_probability=config.success_probability
    )


def trigger_stealthed_attack(step: int, swarms: List[UAVSwarm]):
    if step == 800:
        for swarm in swarms:
            stealthed_count = 0
            for uav_id, uav in swarm.uavs.items():
                if uav.state == UAVState.STEALTHED:
                    uav.change_state(UAVState.COMPROMISED, step)
                    stealthed_count += 1


def calculate_metrics(swarm_data: Dict) -> Dict:
    stats = swarm_data["statistics"]
    max_running = swarm_data["summary"]["max_running"]
    
    running_counts = [s["running_count"] for s in stats]
    ratios = [s["active_capability_ratio"] for s in stats]
    
    avg_running = np.mean(running_counts)
    min_running = np.min(running_counts)
    max_running_count = np.max(running_counts)
    final_running = running_counts[-1]
    
    availability = np.sum(running_counts) / (len(stats) * max_running) * 100
    
    mean_ratio = np.mean(ratios)
    std_ratio = np.std(ratios)
    stability = 1 - std_ratio / mean_ratio if mean_ratio > 0 else 0
    stability = max(0, min(1, stability))
    
    initial_ratio = ratios[0]
    final_ratio = ratios[-1]
    min_ratio = np.min(ratios)
    recovery_ratio = (final_ratio - min_ratio) / (initial_ratio - min_ratio + 1e-6) if initial_ratio > min_ratio else 0
    # resilience = 1/3 * final_ratio + 1/3 * (1 - min_ratio / initial_ratio) + 1/3 * recovery_ratio
    resilience = 1/3 * final_ratio + 1/3 * (min_ratio / initial_ratio) + 1/3 * recovery_ratio
    
    return {
        'avg_running': avg_running,
        'min_running': min_running,
        'max_running': max_running_count,
        'final_running': final_running,
        'availability': availability,
        'stability': stability,
        'resilience': resilience,
        'final_ratio': final_ratio,
        'min_ratio': min_ratio,
        'initial_ratio': initial_ratio
    }


def run_single_simulation(seed: int, scenario: int, total_steps: int = 1000) -> Tuple[Dict, Dict]:
    np.random.seed(seed)
    
    has_scheduling = scenario in [4, 5]
    swarms = create_all_swarms(has_scheduling)
    
    attack_model = AttackModel()
    if scenario == 1:
        setup_attack_model_scenario1(attack_model)
    elif scenario == 2:
        setup_attack_model_scenario2(attack_model)
    elif scenario == 3:
        setup_attack_model_scenario3(attack_model)
    elif scenario == 4:
        setup_attack_model_scenario4(attack_model)
    elif scenario == 5:
        setup_attack_model_scenario5(attack_model)
    
    for step in range(total_steps + 1):
        for swarm in swarms:
            attack_model.execute_attack(step, swarm.name, swarm.uavs)
            detected_uavs = swarm.detect_anomalies(step)
            swarm.handle_detected_anomalies(detected_uavs, step)
            swarm.update_cleaning_uavs(step)
            swarm.replacement_mechanism(step)
            swarm.handle_compromised_timeout(step)
            swarm.periodic_scheduling(step)
            swarm.record_statistics(step)
        
        if scenario in [4, 5]:
            trigger_stealthed_attack(step, swarms)
    
    metrics_results = {}
    time_series_results = {}
    for swarm in swarms:
        swarm_data = {
            "statistics": [stat.to_dict() for stat in swarm.get_statistics_history()],
            "summary": swarm.get_summary()
        }
        metrics_results[swarm.name] = calculate_metrics(swarm_data)
        
        time_series_results[swarm.name] = {
            'running_counts': [s["running_count"] for s in swarm_data["statistics"]],
            'capability_ratios': [s["active_capability_ratio"] for s in swarm_data["statistics"]],
            'offline_counts': [s["offline_count"] for s in swarm_data["statistics"]],
            'compromised_counts': [s["compromised_count"] for s in swarm_data["statistics"]],
            'times': [s["time"] for s in swarm_data["statistics"]]
        }
    
    return metrics_results, time_series_results


def run_monte_carlo_simulation(num_simulations: int = 500, scenario: int = 1) -> Tuple[Dict, Dict]:
    print("=" * 70)
    print(f"开始蒙特卡洛仿真 - 场景 {scenario}")
    print("=" * 70)
    print(f"仿真次数: {num_simulations}")
    
    swarm_names = ["Baseline", "DHR", "HR", "DR", "DH"]
    metrics_list = {name: [] for name in swarm_names}
    time_series_list = {name: [] for name in swarm_names}
    
    for i in range(num_simulations):
        seed = i + 1
        if (i + 1) % 50 == 0:
            print(f"  完成 {i + 1}/{num_simulations} 次仿真...")
        
        metrics_results, time_series_results = run_single_simulation(seed, scenario)
        
        for name in swarm_names:
            metrics_list[name].append(metrics_results[name])
            time_series_list[name].append(time_series_results[name])
    
    print(f"  完成 {num_simulations}/{num_simulations} 次仿真")
    
    aggregated_results = {}
    aggregated_time_series = {}
    
    for name in swarm_names:
        metrics_data = metrics_list[name]
        
        aggregated_results[name] = {
            'avg_running_mean': np.mean([m['avg_running'] for m in metrics_data]),
            'avg_running_std': np.std([m['avg_running'] for m in metrics_data]),
            'min_running_mean': np.mean([m['min_running'] for m in metrics_data]),
            'min_running_std': np.std([m['min_running'] for m in metrics_data]),
            'final_running_mean': np.mean([m['final_running'] for m in metrics_data]),
            'final_running_std': np.std([m['final_running'] for m in metrics_data]),
            'availability_mean': np.mean([m['availability'] for m in metrics_data]),
            'availability_std': np.std([m['availability'] for m in metrics_data]),
            'stability_mean': np.mean([m['stability'] for m in metrics_data]),
            'stability_std': np.std([m['stability'] for m in metrics_data]),
            'resilience_mean': np.mean([m['resilience'] for m in metrics_data]),
            'resilience_std': np.std([m['resilience'] for m in metrics_data]),
            'final_ratio_mean': np.mean([m['final_ratio'] for m in metrics_data]),
            'final_ratio_std': np.std([m['final_ratio'] for m in metrics_data]),
            'min_ratio_mean': np.mean([m['min_ratio'] for m in metrics_data]),
            'min_ratio_std': np.std([m['min_ratio'] for m in metrics_data]),
        }
        
        ts_data = time_series_list[name]
        aggregated_time_series[name] = {
            'running_counts_mean': np.mean([ts['running_counts'] for ts in ts_data], axis=0),
            'running_counts_std': np.std([ts['running_counts'] for ts in ts_data], axis=0),
            'capability_ratios_mean': np.mean([ts['capability_ratios'] for ts in ts_data], axis=0),
            'capability_ratios_std': np.std([ts['capability_ratios'] for ts in ts_data], axis=0),
            'offline_counts_mean': np.mean([ts['offline_counts'] for ts in ts_data], axis=0),
            'offline_counts_std': np.std([ts['offline_counts'] for ts in ts_data], axis=0),
            'compromised_counts_mean': np.mean([ts['compromised_counts'] for ts in ts_data], axis=0),
            'compromised_counts_std': np.std([ts['compromised_counts'] for ts in ts_data], axis=0),
            'times': ts_data[0]['times']
        }
    
    return aggregated_results, aggregated_time_series


def generate_statistics_table(results: Dict, scenario: int):
    swarm_names = ["Baseline", "DHR", "HR", "DR", "DH"]
    
    data = []
    for name in swarm_names:
        r = results[name]
        data.append([
            name,
            f"{r['avg_running_mean']:.2f} ± {r['avg_running_std']:.2f}",
            f"{r['min_running_mean']:.2f} ± {r['min_running_std']:.2f}",
            f"{r['final_running_mean']:.2f} ± {r['final_running_std']:.2f}",
            f"{r['availability_mean']:.2f} ± {r['availability_std']:.2f}",
            f"{r['stability_mean']:.4f} ± {r['stability_std']:.4f}",
            f"{r['resilience_mean']:.4f} ± {r['resilience_std']:.4f}",
            f"{r['final_ratio_mean']:.2%} ± {r['final_ratio_std']:.2%}",
            f"{r['min_ratio_mean']:.2%} ± {r['min_ratio_std']:.2%}"
        ])
    
    df = pd.DataFrame(data, columns=[
        'Swarm Type',
        'Avg. Active UAVs',
        'Min. Active UAVs',
        'Final Active UAVs',
        'Availability (%)',
        'Stability Score',
        'Resilience Score',
        'Final Capability Ratio',
        'Min. Capability Ratio'
    ])
    
    latex_table = df.to_latex(index=False, escape=False, column_format='lcccccccc')
    
    output_file = f'monte_carlo_statistics_scenario{scenario}.txt'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write(f"蒙特卡洛仿真统计结果 - 场景 {scenario}\n")
        f.write(f"仿真次数: 500\n")
        f.write("=" * 70 + "\n\n")
        f.write("统计表格 (均值 ± 标准差):\n\n")
        f.write(df.to_string(index=True))
        f.write("\n\n")
        f.write("LaTeX 格式:\n\n")
        f.write(latex_table)
        f.write("\n\n")
    
    print(f"\n统计结果已保存至: {output_file}")
    print(df.to_string(index=False))
    
    return df


def plot_time_series_averages(all_time_series: Dict):
    swarm_names = ["Baseline", "HR", "DR", "DH", "DHR"]
    scenario_names = ["Scenario 1", "Scenario 2", "Scenario 3", "Scenario 4", "Scenario 5"]
    scenario_colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    # fig.suptitle('Average Time Series Across All Scenarios', fontsize=18, fontweight='bold')
    
    swarm_idx = 0
    labels = ['a)', 'b)', 'c)', 'd)', 'e)']
    for swarm_name in swarm_names:
        row = swarm_idx // 3
        col = swarm_idx % 3
        ax = axes[row, col]
        
        for i, scenario in enumerate([1, 2, 3, 4, 5]):
            ts = all_time_series[scenario][swarm_name]
            times = ts['times']
            means = ts['running_counts_mean']
            stds = ts['running_counts_std']
            
            ax.plot(times, means, label=scenario_names[i], 
                   color=scenario_colors[i], alpha=0.8, linewidth=2)
            ax.fill_between(times, means - stds, means + stds, 
                         color=scenario_colors[i], alpha=0.15)
        
        ax.set_xlabel('Simulation Step', fontsize=14, fontweight='bold')
        ax.set_ylabel('Number of Active UAVs', fontsize=14, fontweight='bold')
        ax.set_title(f'{labels[swarm_idx]} {swarm_name}: Active UAVs Over Time', fontsize=15, fontweight='bold')
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_ylim(0, 26)
        
        swarm_idx += 1
    
    axes[1, 2].axis('off')
    legend_ax = axes[1, 2]
    legend_handles = []
    legend_labels = []
    for i, scenario in enumerate([1, 2, 3, 4, 5]):
        line = mlines.Line2D([0], [0], color=scenario_colors[i], alpha=0.8, linewidth=2)
        legend_handles.append(line)
        legend_labels.append(scenario_names[i])
    legend_ax.legend(legend_handles, legend_labels, loc='lower right', fontsize=14, frameon=True, 
                   title='Scenarios', title_fontsize=15, facecolor='white', framealpha=0.9)
    legend_ax.set_facecolor('white')
    
    plt.tight_layout()
    pdf_path = 'D:/workP/Electronic/DHR UAVs latexcode/figures/monte_carlo_time_series_averages.pdf'
    svg_path = 'D:/workP/Electronic/DHR UAVs latexcode/figures/monte_carlo_time_series_averages.svg'
    plt.savefig(pdf_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    print("\n时间序列平均图已保存至: monte_carlo_time_series_averages.pdf 和 .svg")
    plt.show()


def plot_capability_ratio_averages(all_time_series: Dict):
    swarm_names = ["Baseline", "HR", "DR", "DH", "DHR"]
    scenario_names = ["Scenario 1", "Scenario 2", "Scenario 3", "Scenario 4", "Scenario 5"]
    scenario_colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    # fig.suptitle('Average Capability Ratio Over Time Across All Scenarios', fontsize=18, fontweight='bold')
    
    swarm_idx = 0
    labels = ['a)', 'b)', 'c)', 'd)', 'e)']
    for swarm_name in swarm_names:
        row = swarm_idx // 3
        col = swarm_idx % 3
        ax = axes[row, col]
        
        for i, scenario in enumerate([1, 2, 3, 4, 5]):
            ts = all_time_series[scenario][swarm_name]
            times = ts['times']
            means = ts['capability_ratios_mean']
            stds = ts['capability_ratios_std']
            
            ax.plot(times, means, label=scenario_names[i], 
                   color=scenario_colors[i], alpha=0.8, linewidth=2)
            ax.fill_between(times, means - stds, means + stds, 
                         color=scenario_colors[i], alpha=0.15)
        
        ax.set_xlabel('Simulation Step', fontsize=14, fontweight='bold')
        ax.set_ylabel('Capability Ratio', fontsize=14, fontweight='bold')
        ax.set_title(f'{labels[swarm_idx]} {swarm_name}: Capability Ratio Over Time', fontsize=15, fontweight='bold')
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_ylim(0, 1.05)
        ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.set_yticklabels(['0%', '25%', '50%', '75%', '100%'])
        
        swarm_idx += 1
    
    axes[1, 2].axis('off')
    legend_ax = axes[1, 2]
    legend_handles = []
    legend_labels = []
    for i, scenario in enumerate([1, 2, 3, 4, 5]):
        line = mlines.Line2D([0], [0], color=scenario_colors[i], alpha=0.8, linewidth=2)
        legend_handles.append(line)
        legend_labels.append(scenario_names[i])
    legend_ax.legend(legend_handles, legend_labels, loc='lower right', fontsize=14, frameon=True, 
                   title='Scenarios', title_fontsize=15, facecolor='white', framealpha=0.9)
    legend_ax.set_facecolor('white')
    
    plt.tight_layout()
    pdf_path = 'D:/workP/Electronic/DHR UAVs latexcode/figures/monte_carlo_capability_ratio_averages.pdf'
    svg_path = 'D:/workP/Electronic/DHR UAVs latexcode/figures/monte_carlo_capability_ratio_averages.svg'
    plt.savefig(pdf_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    print("能力比率时间序列图已保存至: monte_carlo_capability_ratio_averages.pdf 和 .svg")
    plt.show()


def plot_integrated_comparison(all_results: Dict):
    swarm_names = ["Baseline", "HR", "DR", "DH", "DHR"]
    scenario_names = ["Scenario 1", "Scenario 2", "Scenario 3", "Scenario 4", "Scenario 5"]
    swarm_colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    # fig.suptitle('Performance Comparison Across All Five Scenarios', fontsize=18, fontweight='bold')
    
    ax1 = axes[0, 0]
    x = np.arange(len(scenario_names))
    width = 0.15
    for i, swarm_name in enumerate(swarm_names):
        availabilities = [all_results[scenario+1][swarm_name]['availability_mean'] for scenario in range(5)]
        availabilities_std = [all_results[scenario+1][swarm_name]['availability_std'] for scenario in range(5)]
        bars = ax1.bar(x + i*width, availabilities, width,
                       yerr=availabilities_std, capsize=4,
                       label=swarm_name,
                       color=swarm_colors[i],
                       alpha=0.7, edgecolor='black', linewidth=1)
        for j, bar in enumerate(bars):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + availabilities_std[j] + 2,
                    f'{height:.1f}', ha='center', va='bottom', fontsize=8)
    ax1.set_xlabel('Scenario', fontsize=16, fontweight='bold')
    ax1.set_ylabel('Availability (%)', fontsize=16, fontweight='bold')
    ax1.set_title('a) Availability Across Scenarios', fontsize=16, fontweight='bold')
    ax1.set_xticks(x + width*2)
    ax1.set_xticklabels(scenario_names, fontsize=14)
    ax1.legend(fontsize=12, loc='best', ncol=1)
    ax1.grid(True, alpha=0.3, axis='y', linestyle='--')
    ax1.set_ylim(0, 110)
    
    ax2 = axes[0, 1]
    for i, swarm_name in enumerate(swarm_names):
        stabilities = [all_results[scenario+1][swarm_name]['stability_mean'] for scenario in range(5)]
        stabilities_std = [all_results[scenario+1][swarm_name]['stability_std'] for scenario in range(5)]
        bars = ax2.bar(x + i*width, stabilities, width,
                       yerr=stabilities_std, capsize=4,
                       label=swarm_name,
                       color=swarm_colors[i],
                       alpha=0.7, edgecolor='black', linewidth=1)
        for j, bar in enumerate(bars):
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + stabilities_std[j] + 0.02,
                    f'{height:.3f}', ha='center', va='bottom', fontsize=8)
    ax2.set_xlabel('Scenario', fontsize=16, fontweight='bold')
    ax2.set_ylabel('Stability Score', fontsize=16, fontweight='bold')
    ax2.set_title('b) Stability Score Across Scenarios', fontsize=16, fontweight='bold')
    ax2.set_xticks(x + width*2)
    ax2.set_xticklabels(scenario_names, fontsize=14)
    ax2.legend(fontsize=12, loc='best', ncol=1)
    ax2.grid(True, alpha=0.3, axis='y', linestyle='--')
    ax2.set_ylim(0, 1.1)
    
    ax3 = axes[1, 0]
    for i, swarm_name in enumerate(swarm_names):
        resiliences = [all_results[scenario+1][swarm_name]['resilience_mean'] for scenario in range(5)]
        resiliences_std = [all_results[scenario+1][swarm_name]['resilience_std'] for scenario in range(5)]
        bars = ax3.bar(x + i*width, resiliences, width,
                       yerr=resiliences_std, capsize=4,
                       label=swarm_name,
                       color=swarm_colors[i],
                       alpha=0.7, edgecolor='black', linewidth=1)
        for j, bar in enumerate(bars):
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height + resiliences_std[j] + 0.02,
                    f'{height:.3f}', ha='center', va='bottom', fontsize=8)
    ax3.set_xlabel('Scenario', fontsize=16, fontweight='bold')
    ax3.set_ylabel('Resilience Score', fontsize=16, fontweight='bold')
    ax3.set_title('c) Resilience Score Across Scenarios', fontsize=16, fontweight='bold')
    ax3.set_xticks(x + width*2)
    ax3.set_xticklabels(scenario_names, fontsize=14)
    ax3.legend(fontsize=12, loc='best', ncol=1)
    ax3.grid(True, alpha=0.3, axis='y', linestyle='--')
    ax3.set_ylim(0, 1.1)
    
    ax4 = axes[1, 1]
    for i, swarm_name in enumerate(swarm_names):
        final_ratios = [all_results[scenario+1][swarm_name]['final_ratio_mean'] for scenario in range(5)]
        final_ratios_std = [all_results[scenario+1][swarm_name]['final_ratio_std'] for scenario in range(5)]
        bars = ax4.bar(x + i*width, final_ratios, width,
                       yerr=final_ratios_std, capsize=4,
                       label=swarm_name,
                       color=swarm_colors[i],
                       alpha=0.7, edgecolor='black', linewidth=1)
        for j, bar in enumerate(bars):
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height + final_ratios_std[j] + 0.02,
                    f'{height:.2f}', ha='center', va='bottom', fontsize=8)
    ax4.set_xlabel('Scenario', fontsize=16, fontweight='bold')
    ax4.set_ylabel('Final Capability Ratio', fontsize=16, fontweight='bold')
    ax4.set_title('d) Final Capability Ratio Across Scenarios', fontsize=16, fontweight='bold')
    ax4.set_xticks(x + width*2)
    ax4.set_xticklabels(scenario_names, fontsize=14)
    ax4.legend(fontsize=12, loc='best', ncol=1)
    ax4.grid(True, alpha=0.3, axis='y', linestyle='--')
    ax4.set_ylim(0, 1.1)
    
    plt.tight_layout()
    pdf_path = 'D:/workP/Electronic/DHR UAVs latexcode/figures/monte_carlo_integrated_all_scenarios.pdf'
    svg_path = 'D:/workP/Electronic/DHR UAVs latexcode/figures/monte_carlo_integrated_all_scenarios.svg'
    plt.savefig(pdf_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    print("\n集成对比图已保存至: monte_carlo_integrated_all_scenarios.pdf 和 .svg")
    plt.show()


def monte_carlo_time_series_by_scenario(all_time_series: Dict):
    swarm_names = ["Baseline", "HR", "DR", "DH", "DHR"]
    scenario_names = ["Scenario 1", "Scenario 2", "Scenario 3", "Scenario 4", "Scenario 5"]
    swarm_colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    # fig.suptitle('Number of Active UAVs Over Time by Scenario', fontsize=18, fontweight='bold')
    
    labels = ['a)', 'b)', 'c)', 'd)', 'e)']
    for scenario_idx, scenario in enumerate([1, 2, 3, 4, 5]):
        row = scenario_idx // 3
        col = scenario_idx % 3
        ax = axes[row, col]
        
        for swarm_idx, swarm_name in enumerate(swarm_names):
            ts = all_time_series[scenario][swarm_name]
            times = ts['times']
            means = ts['running_counts_mean']
            stds = ts['running_counts_std']
            
            ax.plot(times, means, label=swarm_name, 
                   color=swarm_colors[swarm_idx], alpha=0.8, linewidth=2)
            ax.fill_between(times, means - stds, means + stds, 
                         color=swarm_colors[swarm_idx], alpha=0.15)
        
        ax.set_xlabel('Simulation Step', fontsize=14, fontweight='bold')
        ax.set_ylabel('Number of Active UAVs', fontsize=14, fontweight='bold')
        ax.set_title(f'{labels[scenario_idx]} {scenario_names[scenario_idx]}: Active UAVs Over Time', fontsize=15, fontweight='bold')
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_ylim(0, 26)
    
    axes[1, 2].axis('off')
    legend_ax = axes[1, 2]
    legend_handles = []
    legend_labels = []
    for swarm_idx, swarm_name in enumerate(swarm_names):
        line = mlines.Line2D([0], [0], color=swarm_colors[swarm_idx], alpha=0.8, linewidth=2)
        legend_handles.append(line)
        legend_labels.append(swarm_name)
    legend_ax.legend(legend_handles, legend_labels, loc='lower right', fontsize=14, frameon=True, 
                   title='Swarm Types', title_fontsize=15, facecolor='white', framealpha=0.9)
    legend_ax.set_facecolor('white')
    
    plt.tight_layout()
    pdf_path = 'D:/workP/Electronic/DHR UAVs latexcode/figures/monte_carlo_time_series_by_scenario.pdf'
    svg_path = 'D:/workP/Electronic/DHR UAVs latexcode/figures/monte_carlo_time_series_by_scenario.svg'
    plt.savefig(pdf_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    print("\n按场景的时间序列图已保存至: monte_carlo_time_series_by_scenario.pdf 和 .svg")
    plt.show()


def plot_heatmap_comparison(all_results: Dict):
    swarm_names = ["Baseline", "HR", "DR", "DH", "DHR"]
    scenario_names = ["Scenario 1", "Scenario 2", "Scenario 3", "Scenario 4", "Scenario 5"]
    metrics = ['Availability', 'Stability', 'Resilience', 'Final Ratio']
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    # fig.suptitle('Performance Heatmap Across Scenarios and Swarm Types', fontsize=18, fontweight='bold')
    
    for idx, metric in enumerate(metrics):
        row = idx // 2
        col = idx % 2
        ax = axes[row, col]
        
        if metric == 'Availability':
            data = np.array([[all_results[s+1][name]['availability_mean'] for name in swarm_names] 
                            for s in range(5)])
            vmin, vmax = 0, 100
            cmap = 'RdYlGn'
            fmt = '.1f'
        elif metric == 'Stability':
            data = np.array([[all_results[s+1][name]['stability_mean'] for name in swarm_names] 
                            for s in range(5)])
            vmin, vmax = 0, 1
            cmap = 'RdYlGn'
            fmt = '.3f'
        elif metric == 'Resilience':
            data = np.array([[all_results[s+1][name]['resilience_mean'] for name in swarm_names] 
                            for s in range(5)])
            vmin, vmax = 0, 1
            cmap = 'RdYlGn'
            fmt = '.3f'
        else:
            data = np.array([[all_results[s+1][name]['final_ratio_mean'] for name in swarm_names] 
                            for s in range(5)])
            vmin, vmax = 0, 1
            cmap = 'RdYlGn'
            fmt = '.2f'
        
        im = ax.imshow(data, cmap=cmap, vmin=vmin, vmax=vmax, aspect='auto')
        
        ax.set_xticks(np.arange(len(swarm_names)))
        ax.set_yticks(np.arange(len(scenario_names)))
        ax.set_xticklabels(swarm_names, fontsize=14)
        ax.set_yticklabels(scenario_names, fontsize=14)
        
        for i in range(len(scenario_names)):
            for j in range(len(swarm_names)):
                text = ax.text(j, i, format(data[i, j], fmt),
                             ha="center", va="center", color="black", fontsize=11, fontweight='bold')
        
        ax.set_title(f'{["a)", "b)", "c)", "d)"][idx]} {metric}', fontsize=16, fontweight='bold')
        
        cbar = plt.colorbar(im, ax=ax)
        if metric == 'Availability':
            cbar.set_label('%', rotation=270, labelpad=20, fontsize=14, fontweight='bold')
        else:
            cbar.set_label('Score', rotation=270, labelpad=20, fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    pdf_path = 'D:/workP/Electronic/DHR UAVs latexcode/figures/monte_carlo_heatmap_comparison.pdf'
    svg_path = 'D:/workP/Electronic/DHR UAVs latexcode/figures/monte_carlo_heatmap_comparison.svg'
    plt.savefig(pdf_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    print("\n热力图已保存至: monte_carlo_heatmap_comparison.pdf 和 .svg")
    plt.show()


if __name__ == "__main__":
    num_simulations = 500
    results_filename = 'monte_carlo_results.pkl'
    
    print(f"\n{'='*70}")
    print("检查是否存在已保存的仿真结果...")
    print(f"{'='*70}")
    
    all_results, all_time_series = load_results(results_filename)
    
    if all_results is None:
        print("\n未找到已保存的仿真结果，开始运行蒙特卡洛仿真...")
        all_results = {}
        all_time_series = {}
        
        for scenario in [1, 2, 3, 4, 5]:
            print(f"\n{'='*70}")
            print(f"运行场景 {scenario} 的蒙特卡洛仿真")
            print(f"{'='*70}")
            
            results, time_series = run_monte_carlo_simulation(num_simulations, scenario)
            all_results[scenario] = results
            all_time_series[scenario] = time_series
            
            df = generate_statistics_table(results, scenario)
        
        save_results(all_results, all_time_series, results_filename)
    else:
        print("\n已加载已保存的仿真结果，跳过仿真步骤...")
        print("如果需要重新运行仿真，请删除 monte_carlo_results.pkl 文件")
    
    print(f"\n{'='*70}")
    print("生成时间序列平均图")
    print(f"{'='*70}")
    plot_time_series_averages(all_time_series)
    plot_capability_ratio_averages(all_time_series)
    monte_carlo_time_series_by_scenario(all_time_series)
    
    print(f"\n{'='*70}")
    print("生成集成对比图")
    print(f"{'='*70}")
    plot_integrated_comparison(all_results)
    
    print(f"\n{'='*70}")
    print("生成热力图")
    print(f"{'='*70}")
    plot_heatmap_comparison(all_results)
    
    print(f"\n{'='*70}")
    print("蒙特卡洛仿真全部完成!")
    print(f"{'='*70}")
