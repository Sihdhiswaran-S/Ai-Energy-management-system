from preprocessing import compute_co2_saving


def compute_cost(energy_kwh, tariff):
    return energy_kwh * tariff


def optimize(predicted_energy, context):
    # context: {tariff, occupancy, timestamp, baseline_energy, non_essential_percent}
    tariff = context.get('tariff', 5)
    baseline = context.get('baseline', predicted_energy)
    non_essential_percent = context.get('non_essential_percent', 0.2)

    original_cost = compute_cost(predicted_energy, tariff)

    # Simple rule: if peak tariff (>=8) and predicted_energy > baseline*1.05, shift non-essential
    shifted_energy = predicted_energy
    actions = []
    if tariff >= 8 and predicted_energy > baseline * 1.05:
        shift_amount = predicted_energy * non_essential_percent
        shifted_energy = predicted_energy - shift_amount
        actions.append({'action': 'shift_non_essential', 'kwh_shifted': shift_amount})

    optimized_cost = compute_cost(shifted_energy, tariff)
    energy_saved = predicted_energy - shifted_energy
    co2_saved = compute_co2_saving(energy_saved)

    recommendation = 'No action needed.' if not actions else f"Actions: {actions}"

    return {
        'predicted_energy': float(predicted_energy),
        'original_cost': float(original_cost),
        'optimized_cost': float(optimized_cost),
        'energy_saved': float(energy_saved),
        'co2_reduction': float(co2_saved),
        'recommendation': recommendation,
        'actions': actions
    }
