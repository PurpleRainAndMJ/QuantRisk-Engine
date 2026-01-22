# --- SCRIPT DE DIAGNOSTIC ---
model = VolatilityModel(data['returns'])
evt = EVTEngine(data['returns'])

# Test GARCH
garch_95 = model.forecast_garch_var(0.95)
garch_99 = model.forecast_garch_var(0.99)

# Test EVT
evt_95 = evt.calculate_evt_var(0.95)
evt_99 = evt.calculate_evt_var(0.99)

print(f"\n🔍 VERIFICATION DE LA SENSIBILITÉ :")
print("-" * 40)
print(f"GARCH 95% : {garch_95:.4%} | GARCH 99% : {garch_99:.4%}")
print(f"EVT 95%   : {evt_95:.4%} | EVT 99%   : {evt_99:.4%}")
print("-" * 40)

if abs(garch_99) > abs(garch_95):
    print("✅ LOGIQUE RESPECTÉE : La VaR 99% est plus sévère que la 95%.")
else:
    print("❌ ERREUR : La VaR ne réagit pas au niveau de confiance.")