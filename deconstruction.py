#!/usr/bin/python3
# deconstruction.py
from .FA import Company
import math
import re

class Ratio_Components(Company):
    RATIO_MAP = {
    "ROE" : {
        "components": {'1' : ["net_profit_margin", "asset_turnover", "equity_multiplier"]},
        "type": {'1' : ["multiplicative"]},
        "formula": {'1' : "net_profit_margin * asset_turnover * equity_multiplier"},
        "aliases": ["ROE"],
    },

    "ROA" : {
        "components": {'1' : ["net_profit_margin", "asset_turnover"]},
        "type": {'1' : ["multiplicative"]},
        "formula": {'1' : "net_profit_margin * asset_turnover"},
        "aliases": ["ROA"],
    },

    "net_profit_margin" : {
        "components": {'1' : ["tax_burden", "interest_burden", "operating_profit_margin"]},
        "type": {'1' : ["multiplicative"]},
        "formula": {'1' : "tax_burden * interest_burden * operating_profit_margin"},
        "aliases": ["net_profit_margin"],
    },

    "price_to_earnings" : {
        "components": {'1' : ["price_to_book", "return_on_equity"], '2': ["price_to_sales", "net_profit_margin"]},
        "type": {'1' : ["fraction"], '2': ["fraction"]},
        "formula": {'1' : "price_to_book / return_on_equity", '2': "price_to_sales / net_profit_margin"},
        "aliases": ["price_to_earnings"],
    },

    "price_to_sales" : {
        "components": {'1' : ["price_to_earnings", "net_profit_margin"]},
        "type": {'1' : ["multiplicative"]},
        "formula": {'1' : "price_to_earnings * net_profit_margin"},
        "aliases": ["price_to_sales"],
    },

    "price_to_book" : {
        "components": {'1' : ["price_to_earnings", "return_on_equity"]},
        "type": {'1' : ["multiplicative"]},
        "formula": {'1' : "price_to_earnings * return_on_equity"},
        "aliases": ["price_to_book"],
    },

    "ROCE": {
        "components": {'1' : ["operating_profit_margin", "capital_turnover"]},
        "type": {'1' : ["multiplicative"]},
        "formula": {'1' : "operating_profit_margin * capital_turnover"},
        "aliases": ["ROCE"],
    },

}

    def __init__(self, name: str):
        super().__init__(name)  # calls Company's __init__, gives you financial_inputs and output

    def get_components(self, year, quarter, ratio_name):
        """
        Get the components of a ratio for a specific year and quarter.

        Args:
            year (int): The year for which to get the components.
            quarter (int): The quarter for which to get the components.
            ratio_name (str): The name of the ratio.
        """
        ratio_info = self.RATIO_MAP.get(ratio_name)
        if not ratio_info:
            raise ValueError(f"Ratio '{ratio_name}' not found in RATIO_MAP.")

        components = {}
        for key, component_list in ratio_info["components"].items():
            components[key] = {}
            components[key]['type'] = ratio_info["type"][key]
            for component in component_list:
                # Fetch the value of the component from company_ratios
                target_component = self.financial_inputs[year][quarter]['metrics'].get(component)
                ratio_formula = self.RATIO_MAP[ratio_name]["formula"][key]  # Get the formula for the ratio
                contribution = self.component_contribution( component, year, quarter, ratio_formula, ratio_info["type"][key][0])
                breakdown = self.recurse(component, year, quarter)
                components[key][component] = {
                    'value':        target_component,
                    'contribution': contribution,
                    'breakdown':    breakdown
                }
                
        return components
        
    def component_contribution(self, tgt_compnt_name, year, quarter, ratio_formula, type):
        """
        Calculate the contribution of each component to the specified ratio.

        Args:
            tgt_compnt_name (str): The name of the component.
            year (int): The year for which to calculate the contribution.
            quarter (str): The quarter for which to calculate the contribution.
            ratio_formula (str): The formula for the ratio.
            type (str): The type of the ratio.
        Returns:
            str: The contribution of the component to the ratio as a percentage.
        """
        try:
            from simpleeval import simple_eval
        except ImportError:
            raise ImportError("simpleeval package is required for custom metric evaluation.")
        
        contribution = 0.0

        if type == 'fraction':
            sides = ratio_formula.split('/')
            numerator_components = re.split(r'[\*\+\-]', sides[0].strip())
            denominator_components = re.split(r'[\*\+\-]', sides[1].strip())

            compnt_dict = {}
            numr_comp = {}
            denr_comp = {}
            for compnt in numerator_components:
                compnt = compnt.strip()
                compnt_dict[compnt] = math.log10(self.financial_inputs[year][quarter]['metrics'].get(compnt, 1))
                numr_comp[compnt] = math.log10(self.financial_inputs[year][quarter]['metrics'].get(compnt, 1))

            for compnt in denominator_components:
                compnt = compnt.strip()
                compnt_dict[compnt] = -math.log10(self.financial_inputs[year][quarter]['metrics'].get(compnt, 1))
                denr_comp[compnt] = math.log10(self.financial_inputs[year][quarter]['metrics'].get(compnt, 1))

            ratio_value = sum(compnt_dict.values())
            
            if tgt_compnt_name in numr_comp:
                contribution = (compnt_dict[tgt_compnt_name] / ratio_value) * 100

            elif tgt_compnt_name in denr_comp:
                contribution = (compnt_dict[tgt_compnt_name] / ratio_value) * 100
           

        elif type == 'multiplicative':
            # components = re.findall(r'[a-zA-Z_0-9]+|[\+\-\*/\(\)]', ratio_formula)
            individual_components = components = re.split(r'[\*/\+-]', ratio_formula)
            compnt_dict = {}
            for compnt in individual_components:
                compnt_dict[compnt] = math.log10(self.financial_inputs[year][quarter]['metrics'].get(compnt, 1))
            
            ratio_value = sum(compnt_dict.values())
            compnt_dict.update({'ratio_value': ratio_value})
            contribution = (compnt_dict.get(tgt_compnt_name, 0) / ratio_value) * 100

        return f"{contribution:.2f}%"

    def recurse(self, component_name, year, quarter):
        if component_name in self.RATIO_MAP:
            return self.get_components(year, quarter, component_name)
        return None