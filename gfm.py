#!/usr/bin/python3
#gfm.py
import json
import pprint

def read_file(file_name, target_file):
    with open(file_name, 'r') as ref_file, open(target_file, 'r') as tgt:
        data = json.load(ref_file)
        target = json.load(tgt)

    return data, target

def target_factor(data, target):
    factor = {'2024': {}, '2025': {}}
    keys = ['revenue', 'gross_profit', 'operating_profit', 'net_finance_cost_income', 'profit_for_the_period', 'earnings_per_share']
    for i in keys:
        if i != 'earnings_per_share':
            factor['2024'][i] = ((int(target['2026']['Q1'][i]) - int(data['2024']['Q1'][i])) / int(data['2024']['Q1'][i]))
            factor['2025'][i] = ((int(target['2026']['Q1'][i]) - int(data['2025']['Q1'][i])) / int(data['2025']['Q1'][i]))
        else:
            factor['2024'][i] = round((float(target['2026']['Q1'][i]) - float(data['2024']['Q1'][i])) / float(data['2024']['Q1'][i]), 2)
            factor['2025'][i] = round((float(target['2026']['Q1'][i]) - float(data['2025']['Q1'][i])) / float(data['2025']['Q1'][i]), 2)
    return factor

def prediction(data, target, factor):
    forecast = {'Q2': {}, 'Q3': {}, 'Q4': {}}
    keys = ['revenue', 'gross_profit', 'operating_profit', 'net_finance_cost_income', 'profit_for_the_period', 'earnings_per_share']
    for quarter in forecast:
        for i in keys:
            val_2024 = int(data['2024'][quarter][i]) * int(1 + factor['2024'][i])
            val_2025 = int(data['2025'][quarter][i]) * int(1 + factor['2025'][i])
            if i != 'earnings_per_share':
                forecast[quarter][i] = f"{int((val_2024 + val_2025) / 2) : _}"
            else:
                forecast[quarter][i] = round(float((val_2024 + val_2025) / 2), 2)

    return forecast

def FIN_YEAR_26(target, forecast):
    keys = ['revenue', 'gross_profit', 'operating_profit', 'net_finance_cost_income', 'profit_for_the_period', 'earnings_per_share']
    target['2026'].update(forecast)   
    FY_26 = target
    FY_26['2026']['full_year'] = {}
    for i in keys:
        if i != 'earnings_per_share':
            FY_26['2026']['full_year'][i] = f"{int(FY_26['2026']['Q1'][i]) + int(FY_26['2026']['Q2'][i]) + int(FY_26['2026']['Q3'][i]) + int(FY_26['2026']['Q4'][i]) : _}"
        else:
             FY_26['2026']['full_year'][i] = (FY_26['2026']['Q1'][i]) + (FY_26['2026']['Q2'][i]) + (FY_26['2026']['Q3'][i]) + (FY_26['2026']['Q4'][i])
    
    return FY_26

def price_valuation_and_return(FY_26, data):
    outstanding_shares = 2_926_132_000
    mkt_cap = 555_820_000_000
    FY_2025_EPS = (float(data['2025']['Q1']['earnings_per_share']) + 
               float(data['2025']['Q2']['earnings_per_share']) + 
               float(data['2025']['Q3']['earnings_per_share']) + 
               float(data['2025']['Q4']['earnings_per_share']))

    FY_2025_RPS = round(
        (int(data['2025']['Q1']['revenue']) + 
        int(data['2025']['Q2']['revenue']) + 
        int(data['2025']['Q3']['revenue']) + 
        int(data['2025']['Q4']['revenue'])) / outstanding_shares, 2)
        
    current_share_price = round((mkt_cap / outstanding_shares), 2)
    current_PE_ratio = round(current_share_price / FY_2025_EPS, 2)
    current_PS_ratio = round(current_share_price / FY_2025_RPS, 2)

    future_PE_ratio = round(current_share_price / int(FY_26['2026']['full_year']['earnings_per_share']), 2) # assuming current share price remains the same
    future_PS_ratio = round(current_share_price / (int(FY_26['2026']['full_year']['revenue']) / outstanding_shares), 2)

    return_from_PE = ((current_PE_ratio - future_PE_ratio) / current_PE_ratio) * 100
    return_from_PS = ((current_PS_ratio - future_PS_ratio) / current_PS_ratio) * 100

    gross_profit_margin = round(float(FY_26['2026']['full_year']['gross_profit']) / int(FY_26['2026']['full_year']['revenue']), 2)
    operating_profit_margin = round(float(FY_26['2026']['full_year']['operating_profit']) / int(FY_26['2026']['full_year']['revenue']), 2)
    net_profit_margin = round(float(FY_26['2026']['full_year']['profit_for_the_period']) / int(FY_26['2026']['full_year']['revenue']), 2)


    FY_26['valuations'] = {
                    'gross_profit_margin': gross_profit_margin,
                    'operating_profit_margin': operating_profit_margin,
                    'net_profit_margin': net_profit_margin,
                    'future_PE_ratio': future_PE_ratio,
                    'future_PS_ratio': future_PS_ratio,
                    'return_from_PE': return_from_PE,
                    'return_from_PS': return_from_PS
                    }
    
    return FY_26


def save_in_file(FY_26, file_name):
    with open(file_name, 'w') as f:
        json.dump(FY_26, f, indent=4, sort_keys=False)

def main():
    data, target = read_file('uacn_quarterly_financials_(1).json', 'uacn_2026_quarterly_predictions.json')
    factor = target_factor(data, target)
    forecast = prediction(data, target, factor)
    FY_26 = FIN_YEAR_26(target, forecast)
    FY_26 = price_valuation_and_return(FY_26, data)
    save_in_file(FY_26, './full_report.json')


if __name__ == '__main__':
    main()
