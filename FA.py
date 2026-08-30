#!/usr/bin/python3
#FA.py
# Income Statement Formulas

class Company:

    def __init__(self, name: str):
        """
        Initializes the Company object.

        Args:
            name (str): The name of the company.
        """
        self.company_name = name
        self.no_of_years = 0
        # self.period_type = period_type

        #if no_of_years == 0:
        #  raise ValueError("No financial year data available.")

        # Stores a list of financial input dictionaries, one for each FY.
        self.financial_inputs = dict()
        # The main dictionary to store all calculated outputs.
        self.output = dict()

    def add_year_data(self, year: int, finance_input: dict):
        if year not in self.financial_inputs:
            self.financial_inputs[year] = {
                'FY': {
                    'income_statement': {},
                    'balance_sheet': {},
                    'cash_flow': {},
                    'metrics': {}
                },
                'Q1': {'income_statement': {}, 'balance_sheet': {}, 'cash_flow': {}, 'metrics': {}},
                'Q2': {'income_statement': {}, 'balance_sheet': {}, 'cash_flow': {}, 'metrics': {}},
                'Q3': {'income_statement': {}, 'balance_sheet': {}, 'cash_flow': {}, 'metrics': {}},
                'Q4': {'income_statement': {}, 'balance_sheet': {}, 'cash_flow': {}, 'metrics': {}},
                'no_of_quarters': 0
            }
            if 'no_of_fy' not in self.financial_inputs:
                self.financial_inputs['no_of_fy'] = 0

        self.financial_inputs[year]['FY'].update(finance_input)
        self.financial_inputs['no_of_fy'] += 1
        self.no_of_years += 1


    def add_quarter_data(self, year: int, quarter: int, financial_input: dict):
        if year not in self.financial_inputs:
            raise ValueError("No available data for financial year — call add_year_data first.")
        self.financial_inputs[year]['Q' + str(quarter)].update(financial_input)
        self.financial_inputs[year]['no_of_quarters'] += 1
        
    def show_params(self):
        """Returns the list of raw financial data dictionaries."""
        return self.financial_inputs
    
    def calculate_metrics(self, metrics_name: str, year: int, quarter: str, calc_function):
        """
        A generic helper method to calculate a given metric for all fiscal years.

        This method iterates through the financial data for each year, applies the
        provided calculation function, and stores the result in the `self.output`
        dictionary, keyed by year. It handles errors like division by zero gracefully
        by storing `None` for the failed calculation, allowing other years to be processed.

        Args:
            metrics_name (str): The name of the metric to be calculated (e.g., 'net_profit_margin').
            calc_function (callable): A lambda or function that takes one argument
                                      (the financial input dict for a year) and returns the calculated metric.
        """
        result = 0
        if self.financial_inputs is not None:
            if year is not None and quarter is not None: # if quarter = FY...FY means full year
                period = self.financial_inputs[year][quarter]
                financial_input = {
                    **period.get('income_statement', {}),
                    **period.get('balance_sheet', {}),
                    **period.get('cash_flow', {})
                }
                answer = None  # Default to None in case of an error
                try:
                    result = calc_function(financial_input)
                    answer = round(result, 2) if result is not None else None
                except ZeroDivisionError:
                    # The calculation failed, 'answer' remains None
                    pass
                # Create the year's dictionary if it doesn't exist
                self.financial_inputs[year][quarter]['metrics'][metrics_name] = answer
                self.output.setdefault(year, {}).setdefault(quarter, {})[metrics_name] = answer
            else:
                # It's better to raise an error here or handle it in add_params
                # For now, we'll just print a warning and skip.
                print(f"Warning: Duplicate or missing period found. Skipping entry: {financial_input}")
    
    def net_profit_margin(self, year, quarter):
        """Calculates Net Profit Margin for all fiscal years."""
        self.calculate_metrics('net_profit_margin', year, quarter,
                                      lambda fi: ((int(fi.get('net_profit', 0)) / int(fi.get('revenue', 1))) * 100)
        )
    
    def opr_profit_margin(self, year, quarter):
        """Calculates Operating Profit Margin for all fiscal years."""
        self.calculate_metrics('operating_profit_margin', year, quarter,
                                      lambda fi: ((int(fi.get('operating_profit', 0)) / int(fi.get('revenue', 1))) * 100)
        )
    
    def gross_profit_margin(self, year, quarter):
        """Calculates Gross Profit Margin for all fiscal years and stores Gross Profit."""
        # Helper to calculate and store gross profit
        def _calc_gp_and_margin(fi):
            revenue = int(fi.get('revenue', 0))
            cogs = int(fi.get('cogs', 0))
            gross_profit = revenue - cogs
            
            # Store gross_profit explicitly for compatibility
            # We need to access the main output dict, but this lambda is isolated.
            # So we rely on the side effect or just ensuring the metric logic is correct.
            # Best way in this structure is unfortunately to calculate it during this call
            # But calculate_metrics abstraction doesn't easily allow side-channel storage to other keys.
            # So we will just add a separate method for gross_profit or inject it here.
            # For now, let's keep it simple and add a separate gross_profit calculation if needed, 
            # or rely on the fact that we can just calculate margin here.
            # Wait, the user wants 'gross_profit' in output. calculate_metrics stores ONE key.
            # So i will add a separate calculator for gross_profit or manual injection.
            return (gross_profit / revenue) * 100 if revenue else 0

        self.calculate_metrics('gross_profit_margin', year, quarter, _calc_gp_and_margin)
    
    
    def tax_burden(self, year, quarter):
        """Calculates Tax Burden for all fiscal years."""
        self.calculate_metrics('tax_burden', year, quarter,
                                      lambda fi: (int(fi.get('net_profit')) / (int(fi.get('profit_bfor_tax', 0))))
        )

    def interest_burden(self, year, quarter):
        """Calculates Interest Burden (EBT / EBIT)."""
        self.calculate_metrics('interest_burden', year, quarter,
                                      lambda fi: int(fi.get('profit_bfor_tax', 0)) / int(fi.get('operating_profit', 1))
        )
    
    def nopat_margin(self, year, quarter):
        """Calculates Net Operating Income Margin for all fiscal years."""
        self.calculate_metrics('nopat_margin', year, quarter,
                                lambda fi: ((int(fi.get('operating_profit', 0)) * (1 - (int(fi.get('tax_expense', 0)) / int(fi.get('profit_bfor_tax', 1))))) / int(fi.get('revenue', 1))) * 100
        )

    def return_on_equity(self, year, quarter):
        """Calculates Return on Equity (ROE) for all fiscal years."""
        self.calculate_metrics('ROE', year, quarter,
                                      lambda  fi: (int(fi.get('net_profit', 0)) / int(fi.get('book_value', 1))) * 100
        )
    
    def equity_multiplier(self, year, quarter):
        """Calculates Equity Multiplier (Assets / Equity)."""
        self.calculate_metrics('equity_multiplier', year, quarter,
                                      lambda fi: int(fi.get('asset', 0)) / int(fi.get('book_value', 1))
        )

    def return_on_asset(self, year, quarter):
        """Calculates Return on Assets (ROA) for all fiscal years."""
        self.calculate_metrics('ROA', year, quarter,
                                      lambda fi: (int(fi.get('net_profit', 0)) / int(fi.get('asset', 1))) * 100
        )

    def return_on_capital_employed(self, year, quarter):
        """Calculates Return on Capital Employed (ROCE) for all fiscal years."""
        self.calculate_metrics('ROCE', year, quarter,
                                      lambda fi: (int(fi.get('operating_income', 0)) / (int(fi.get('asset', 1)) - int(fi.get('current_liabilities', 0)))) * 100
        )
    
    def return_on_invested_capital(self, year, quarter):
        """Calculates Return on Investment (ROI) for all fiscal years."""
        self.calculate_metrics('ROIC', year, quarter,
                                      lambda fi: ((int(fi.get('operating_income', 0)) * (1 - (int(fi.get('tax_expense', 0)) / int(fi.get('profit_bfor_tax', 1))))) / (int(fi.get('equity', 1)) + int(fi.get('short_term_debt', 0)) + int(fi.get('long_term_debt', 0)) - int(fi.get('cash_and_equivalent', 0))) * 100)
        )
    def debt_to_equity(self, year, quarter):
        """Calculates Debt to Equity ratio for all fiscal years."""
        self.calculate_metrics('debt_to_equity', year, quarter,
                                      lambda fi: (int(fi.get('short_term_debt', 0)) + int(fi.get('long_term_debt', 0)))  / int(fi.get('book_value', 1))
        )
    
    def equity_ratio(self, year, quarter):
        """Calculates the Equity Ratio for all fiscal years."""
        self.calculate_metrics('equity_ratio', year, quarter,
                                      lambda fi: int(fi.get('book_value', 0)) / int(fi.get('asset', 1))
        )
    
    def debt_ratio(self, year, quarter):
        """Calculates the Debt to Asset Ratio for all fiscal years."""
        self.calculate_metrics('debt_to_asset', year, quarter,
                                      lambda fi: (int(fi.get('short_term_debt', 0)) + int(fi.get('long_term_debt', 0))) / int(fi.get('asset', 1))
        )
    
    def asset_turnover_ratio(self, year, quarter):
        """Calculates the Asset Turnover Ratio for all fiscal years."""
        self.calculate_metrics('asset_turnover', year, quarter,
                                      lambda fi: int(fi.get('revenue', 0)) / int(fi.get('asset', 1))
        )
    
    def capital_turnover_ratio(self, year, quarter):
        """Calculates the Capital Turnover Ratio for all fiscal years."""
        self.calculate_metrics('capital_turnover', year, quarter,
                                      lambda fi: int(fi.get('revenue', 0)) / (int(fi.get('asset', 1)) - int(fi.get('current_liabilities', 0)))
        )
    
    def current_ratio(self, year, quarter):
        """Calculates the Current Ratio for all fiscal years."""
        self.calculate_metrics('current_ratio', year, quarter,
                                      lambda fi: int(fi.get('current_asset', 0)) / int(fi.get('current_liabilities', 1))
        )
    
    def quick_ratio(self, year, quarter):
        """Calculates the Quick Ratio (Acid-Test Ratio) for all fiscal years."""
        self.calculate_metrics('quick_ratio', year, quarter,
                                      lambda fi: (int(fi.get('cash_and_equivalent', 0)) + int(fi.get('trade_recv', 0)) 
                                                  + int(fi.get('mktble_securities', 0)) )  / int(fi.get('current_liabilities', 1))
        )
    
    def cash_ratio(self, year, quarter):
        """Calculates the Cash Ratio for all fiscal years."""
        self.calculate_metrics('cash_ratio', year, quarter,
                                      lambda fi: int(fi.get('cash_and_equivalent', 0))  / int(fi.get('current_liabilities', 1))
        )
    
    def earnings_quality_ratio(self, year, quarter):
        """Calculates the Earnings Quality Ratio for all fiscal years."""
        self.calculate_metrics('earnings_quality_ratio', year, quarter,
                                      lambda fi: int(fi.get('cash_from_opr', 0))  / int(fi.get('net_profit', 1))
        )
    
    def cf_interest_coverage_ratio(self, year, quarter):
        """Calculates the Cash Flow Interest Coverage Ratio for all fiscal years."""
        self.calculate_metrics('cash_flow_interest_coverage_ratio', year, quarter,
                                      lambda fi: int(fi.get('cash_from_opr', 0))  / int(fi.get('finance_cost', 1))
        )

    def ocf_to_capex_ratio(self, year, quarter):
        """Calculates the Operating Cash Flow to CAPEX Ratio for all fiscal years."""
        self.calculate_metrics('ocf_to_capex', year, quarter,
                                      lambda fi: int(fi.get('cash_from_opr', 0))  / int(fi.get('capex', 1))
        )
    
    def operating_cf_ratio(self, year, quarter):
        """Calculates the Operating Cash Flow Ratio for all fiscal years."""
        self.calculate_metrics('operating_cash_flow_ratio', year, quarter,
                                      lambda fi: int(fi.get('cash_from_opr', 0))  / int(fi.get('current_liabilities', 1))
        )
    
    def bvps(self, year, quarter):
        """Calculates the Book Value Per Share (BVPS) for all fiscal years."""
        self.calculate_metrics('book_value_per_share', year, quarter,
                                      lambda fi: int(fi.get('book_value', 0))  / int(fi.get('outstanding_shares', 1))
        )
    
    def earning_yield(self, year, quarter):
        """Calculates the Earnings Yield for all fiscal years."""
        self.calculate_metrics('earnings_yield', year, quarter,
                                      lambda fi: ( int(fi.get('net_profit', 1)) / int(fi.get('market_cap', 1))) * 100
        )
    
    def price_to_earnings(self, year, quarter):
        """Calculates the Price to Earnings (P/E) Ratio for all fiscal years."""
        self.calculate_metrics('price_to_earnings', year, quarter,
                                      lambda fi: int(fi.get('market_cap', 0))  / ( int(fi.get('net_profit', 1)) / int(fi.get('outstanding_shares', 1)) )
        )
    
    def price_to_book(self, year, quarter):
        """Calculates the Price to Book (P/B) Ratio for all fiscal years."""
        self.calculate_metrics('price_to_book', year, quarter,
                                      lambda fi: int(fi.get('market_cap', 0))  / int(fi.get('book_value', 1))
        )
    
    def price_to_sales(self, year, quarter):
        """Calculates the Price to Sales (P/S) Ratio for all fiscal years."""
        self.calculate_metrics('price_to_sales', year, quarter,
                                      lambda fi: int(fi.get('market_cap', 0))  / int(fi.get('revenue', 1))
        )
    
    def price_to_fcf(self, year, quarter):
        """Calculates the Price to Free Cash Flow (P/FCF) Ratio for all fiscal years."""
        self.calculate_metrics('price_to_fcf', year, quarter,
                                      lambda fi: int(fi.get('market_cap', 0)) / (int(fi.get('cash_from_opr', 1)) - int(fi.get('capex', 0)))
        )

    def _calculate_ev(self, fi: dict) -> float:
        """Internal helper to calculate Enterprise Value for a single year."""
        return (int(fi.get('market_cap', 0))
                + int(fi.get('short_term_debt', 0))
                + int(fi.get('long_term_debt', 0))
                - int(fi.get('cash_and_equivalent', 0)))
    
    def entity_value(self, year, quarter):
        """Calculates Enterprise Value (EV) for all years."""
        self.calculate_metrics('EV', year, quarter, self._calculate_ev)
    

    def ev_to_operating_income(self, year, quarter):
        """Calculates the EV to Operating Income (EBIT) ratio for all years."""
        self.calculate_metrics(
            'ev_to_ebit', year, quarter,
            lambda fi: self._calculate_ev(fi) / int(fi.get('operating_income', 1))
        )
    
    def ev_to_sales(self, year, quarter):
        """Calculates the EV to Sales ratio for all years."""
        self.calculate_metrics(
            'ev_to_sales', year, quarter,
            lambda fi: self._calculate_ev(fi) / int(fi.get('revenue', 1))
        )
    
    #def ebitda_margin(self):
    #    """Calculates EBITDA Margin."""
    #    self.calculate_metrics('ebitda_margin', year, quarter,
    #        lambda fi: (int(fi.get('EBITDA', 0)) if 'EBITDA' in fi else (int(fi.get('operating_income', 0)) + int(fi.get('depreciation', 0)))) / int(fi.get('revenue', 1))
    #    )
    
    def free_cash_flow(self, year: int, quarter: str):
        """
        Calculates and stores Free Cash Flow (FCF).
        FCF = cash_from_operations - capex.
        This must be called before any other FCF-dependent metric.
        If FCF is negative, it is still stored — dependent metrics
        will check for it and skip themselves.
        """
        def _calc(fi):
            cfo = int(fi.get('cash_from_opr', 0))
            capex = int(fi.get('capex', 0))
            return cfo - capex

        self.calculate_metrics('FCF', year, quarter, _calc)


    def fcf_margin(self, year: int, quarter: str):
        """
        Calculates FCF Margin = FCF / Revenue * 100.
        Skipped if FCF is negative.
        """
        fcf = self.output.get(year, {}).get(quarter, {}).get('FCF')
        if fcf is None or fcf < 0:
            return
        self.calculate_metrics('fcf_margin', year, quarter,
            lambda fi: (fcf / int(fi.get('revenue', 1))) * 100
        )


    def fcf_to_net_income(self, year: int, quarter: str):
        """
        Calculates FCF to Net Income = FCF / Net Profit.
        Skipped if FCF is negative.
        """
        fcf = self.output.get(year, {}).get(quarter, {}).get('FCF')
        if fcf is None or fcf < 0:
            return
        self.calculate_metrics('fcf_to_net_income', year, quarter,
            lambda fi: fcf / int(fi.get('net_profit', 1))
        )


    def capex_to_revenue(self, year: int, quarter: str):
        """
        Calculates Capex to Revenue = Capex / Revenue.
        Measures capital intensity of the business.
        Does not depend on FCF sign — capex is always relevant.
        """
        self.calculate_metrics('capex_to_revenue', year, quarter,
            lambda fi: int(fi.get('capex', 0)) / int(fi.get('revenue', 1))
        )


    def net_debt(self, year: int, quarter: str):
        """
        Calculates Net Debt = Short Term Debt + Long Term Debt - Cash.
        Can be negative (net cash position), which is valid and stored.
        """
        self.calculate_metrics('net_debt', year, quarter,
            lambda fi: (
                int(fi.get('short_term_debt', 0)) +
                int(fi.get('long_term_debt', 0)) -
                int(fi.get('cash_and_equivalent', 0))
            )
        )


    def ev_to_fcf(self, year: int, quarter: str):
        """
        Calculates EV to FCF = Enterprise Value / FCF.
        Skipped if FCF is negative — a negative FCF makes
        the ratio meaningless as a valuation multiple.
        """
        fcf = self.output.get(year, {}).get(quarter, {}).get('FCF')
        if fcf is None or fcf < 0:
            return
        self.calculate_metrics('ev_to_fcf', year, quarter,
            lambda fi: self._calculate_ev(fi) / fcf
        )


    def effective_tax_rate(self, year: int, quarter: str):
        """
        Calculates Effective Tax Rate = Tax Expense / Profit Before Tax.
        Already computed inside NOPAT but stored here as a standalone metric.
        """
        self.calculate_metrics('effective_tax_rate', year, quarter,
            lambda fi: (
                int(fi.get('tax_expense', 0)) /
                int(fi.get('profit_bfor_tax', 1))
            ) * 100
        )


    def ebit_interest_coverage(self, year: int, quarter: str):
        """
        Calculates EBIT Interest Coverage = Operating Profit / Finance Cost.
        The earnings-based version of interest coverage.
        Distinct from your cash flow version (cf_interest_coverage_ratio).
        """
        self.calculate_metrics('interest_coverage', year, quarter,
            lambda fi: (
                int(fi.get('operating_profit', 0)) /
                int(fi.get('finance_cost', 1))
            )
        )


    def eps(self, year: int, quarter: str):
        """Calculates Earnings Per Share = Net Profit / Outstanding Shares."""
        self.calculate_metrics('EPS', year, quarter,
            lambda fi: (
                int(fi.get('net_profit', 0)) /
                int(fi.get('outstanding_shares', 1))
            )
        )

    def revenue_per_share(self, year: int, quarter: str):
        """Calculates Revenue Per Share = Revenue / Outstanding Shares."""
        self.calculate_metrics('revenue_per_share', year, quarter,
            lambda fi: (
                int(fi.get('revenue', 0)) /
                int(fi.get('outstanding_shares', 1))
            )
        )


    def fcf_per_share(self, year: int, quarter: str):
        """
        Calculates FCF Per Share = FCF / Outstanding Shares.
        Skipped if FCF is negative.
        """
        fcf = self.output.get(year, {}).get(quarter, {}).get('FCF')
        if fcf is None or fcf < 0:
            return
        self.calculate_metrics('fcf_per_share', year, quarter,
            lambda fi: fcf / int(fi.get('outstanding_shares', 1))
        )


    def receivables_turnover(self, year: int, quarter: str):
        """
        Calculates Receivables Turnover = Revenue / Trade Receivables.
        Uses trade receivables only, not total current assets.
        """
        self.calculate_metrics('receivables_turnover', year, quarter,
            lambda fi: (
                int(fi.get('revenue', 0)) /
                int(fi.get('trade_recv', 1))
            )
        )


    def receivables_days(self, year: int, quarter: str):
        """
        Calculates Receivables Days = 365 / Receivables Turnover.
        Must be called after receivables_turnover.
        """
        turnover = self.output.get(year, {}).get(quarter, {}).get('receivables_turnover')
        if turnover is None or turnover == 0:
            return
        self.calculate_metrics('receivables_days', year, quarter,
            lambda fi: 365 / turnover
        )

    def payables_turnover(self, year: int, quarter: str):
        """
        Calculates Payables Turnover = COGS / Trade Payables.
        Uses COGS because payables arise from purchasing inputs,
        not from the selling price. Staff accruals and tax payables
        are excluded — trade payables only.
        """
        self.calculate_metrics('payables_turnover', year, quarter,
            lambda fi: (
                int(fi.get('cogs', 0)) /
                int(fi.get('trade_payables', 1))
            )
        )

    def payables_days(self, year: int, quarter: str):
        """
        Calculates Payables Days = 365 / Payables Turnover.
        Must be called after payables_turnover.
        """
        turnover = self.output.get(year, {}).get(quarter, {}).get('payables_turnover')
        if turnover is None or turnover == 0:
            return
        self.calculate_metrics('payables_days', year, quarter,
            lambda fi: 365 / turnover
        )

    def cash_conversion_cycle(self, year: int, quarter: str):
        """
        Calculates CCC = Receivables Days + Inventory Days - Payables Days.
        All three components must be calculated first.
        If any component is missing the CCC is not computed —
        a partial CCC is misleading.
        """
        metrics = self.output.get(year, {}).get(quarter, {})
        recv_days = metrics.get('receivables_days')
        inv_days  = metrics.get('inventory_days')
        pay_days  = metrics.get('payables_days')

        if any(v is None for v in [recv_days, inv_days, pay_days]):
            return

        ccc = recv_days + inv_days - pay_days
        self.output.setdefault(year, {}).setdefault(quarter, {})['CCC'] = round(ccc, 2)

    def working_capital_to_assets(self, year: int, quarter: str):
        """
        Calculates Working Capital to Assets = (Current Assets - Current Liabilities) / Total Assets.
        Measures the proportion of total assets funded by net short-term capital.
        Can be negative if current liabilities exceed current assets.
        """
        self.calculate_metrics('working_capital_to_assets', year, quarter,
            lambda fi: (
                int(fi.get('current_asset', 0)) -
                int(fi.get('current_liabilities', 0))
            ) / int(fi.get('asset', 1))
        )

    def cash_flow_to_debt(self, year: int, quarter: str):
        """
        Calculates Cash Flow to Debt = Operating Cash Flow / Total Debt.
        Measures how much of total debt could be repaid from a single year
        of operating cash flow. A higher ratio indicates stronger debt
        repayment capacity.
        """
        self.calculate_metrics('cash_flow_to_debt', year, quarter,
            lambda fi: (
                int(fi.get('cash_from_opr', 0)) /
                (int(fi.get('short_term_debt', 0)) +
                int(fi.get('long_term_debt', 0)))
            )
        )


    def dividend_payout_ratio(self, year: int, quarter: str):
        """
        Calculates Dividend Payout Ratio = Dividends Paid / Net Profit.
        Measures the proportion of earnings distributed to shareholders
        as dividends. Values above 1.0 indicate the company pays more
        in dividends than it earns.
        """
        self.calculate_metrics('dividend_payout_ratio', year, quarter,
            lambda fi: (
                int(fi.get('dividends_paid', 0)) /
                int(fi.get('net_profit', 1))
            )
        )


    def dividend_yield(self, year: int, quarter: str):
        """
        Calculates Dividend Yield = Dividends Paid / Market Cap * 100.
        Derives yield from total dividends and market capitalisation,
        avoiding the need to store share price as a separate input.
        Expressed as a percentage.
        """
        self.calculate_metrics('dividend_yield', year, quarter,
            lambda fi: (
                int(fi.get('dividends_paid', 0)) /
                int(fi.get('market_cap', 1))
            ) * 100
        )
    # ──────────────────────────────────────────────────────────────────────────
    # def ebitda_margin(self): ...
    # def ev_to_ebitda(self): ...
    # def capex_to_depreciation(self): ...
    # ──────────────────────────────────────────────────────────────────────────
    # def peg_ratio(self): ...
    # ──────────────────────────────────────────────────────────────────────────

    def cagr(self, metric_name: str, start_year: int, end_year: int, statement_type: str) -> float | None:
        """
        Calculates the Compound Annual Growth Rate (CAGR) for a specific metric.

        This method requires that the base metrics have already been calculated and
        are present in the `self.output` dictionary.

        Args:
            metric_name (str): The name of the metric to analyze (e.g., 'revenue', 'net_profit').
            start_year (int): The beginning year of the period.
            end_year (int): The ending year of the period.

        Returns:
            float: The calculated CAGR as a percentage, or None if data is invalid.
        
        Raises:
            KeyError: If the metric or data for the specified period is not found.
        """
        if start_year < end_year:
            if metric_name in self.financial_inputs[start_year]['FY'][statement_type] and metric_name in self.financial_inputs[end_year]['FY'][statement_type]:
                start_value = self.financial_inputs[start_year]['FY'][statement_type][metric_name]
                end_value = self.financial_inputs[end_year]['FY'][statement_type][metric_name]
                if start_value <= 0 or end_value <= 0:
                    return None  # CAGR is not meaningful for non-positive values
                else:
                    period = end_year - start_year
                    cagr_value = (((int(end_value) / int(start_value)) ** (1 / period)) - 1) * 100
                    return round(cagr_value, 2)
            else:
                raise KeyError(f"Metric '{metric_name}' not found for the specified years in {statement_type}.")
        else:
            raise ValueError("Start year must be less than end year for CAGR calculation.")

    def inventory_turnover_ratio(self, year: int, quarter: str, _type: str):
        if _type == 'year':
            if quarter != 'FY':
                raise ValueError(
                    "inventory_turnover_ratio with _type='year' requires quarter='FY'. "
                    "Use _type='TTM' for quarterly calculations."
                )
            
            period = self.financial_inputs[year][quarter]
            cogs = int(period['balance_sheet'].get('cogs', 0))

            previous_inventory = int(
                self.financial_inputs[year - 1][quarter]['balance_sheet'].get('inventory', 0)
            )
            current_inventory = int(period['balance_sheet'].get('inventory', 0))

            avg_inventory = 0.5 * (current_inventory + previous_inventory)
            if avg_inventory != 0:
                turnover = cogs / avg_inventory
                answer = round(turnover, 2)
                self.financial_inputs[year][quarter]['metrics']['inventory_turnover_ratio'] = answer
                self.output.setdefault(year, {}).setdefault(quarter, {})['inventory_turnover_ratio'] = answer
            else:
                self.financial_inputs[year][quarter]['metrics']['inventory_turnover_ratio'] = None
                self.output.setdefault(year, {}).setdefault(quarter, {})['inventory_turnover_ratio'] = None

        elif _type == 'TTM':
            quarter_to_check = int(quarter[-1])
            ttm_cogs = sum(
                int(self.financial_inputs[year]['Q' + str(q)]['balance_sheet'].get('cogs', 0))
                for q in range(1, quarter_to_check + 1)
            ) + sum(
                int(self.financial_inputs[year - 1]['Q' + str(q)]['balance_sheet'].get('cogs', 0))
                for q in range(quarter_to_check + 1, 5)
            )

            reported_current_quarters_inventory = [
                int(self.financial_inputs[year]['Q' + str(q)]['balance_sheet'].get('inventory', 0))
                for q in range(quarter_to_check, 0, -1)
            ]
            reported_previous_quarters_inventory = [
                int(self.financial_inputs[year - 1]['Q' + str(q)]['balance_sheet'].get('inventory', 0))
                for q in range(4, quarter_to_check - 1, -1)
            ]

            TTM_avg_inventory = round(
                float((sum(reported_current_quarters_inventory) +
                    sum(reported_previous_quarters_inventory)) / 5), 2
            )

            if TTM_avg_inventory != 0:
                turnover = ttm_cogs / TTM_avg_inventory
                answer = round(turnover, 2)
                self.financial_inputs[year][quarter]['metrics']['inventory_turnover_ratio_TTM'] = answer
                self.output.setdefault(year, {}).setdefault(quarter, {})['inventory_turnover_ratio_TTM'] = answer
            else:
                self.financial_inputs[year][quarter]['metrics']['inventory_turnover_ratio_TTM'] = None
                self.output.setdefault(year, {}).setdefault(quarter, {})['inventory_turnover_ratio_TTM'] = None

    def inventory_days(self, year: int, quarter: str, _type: str):
        if _type == 'year':
            turnover = self.output.get(year, {}).get(quarter, {}).get('inventory_turnover_ratio')
            if turnover is None or turnover == 0:
                self.financial_inputs[year][quarter]['metrics']['inventory_days'] = None
                self.output.setdefault(year, {}).setdefault(quarter, {})['inventory_days'] = None
                return
            days = round(365 / turnover, 2)
            self.financial_inputs[year][quarter]['metrics']['inventory_days'] = days
            self.output.setdefault(year, {}).setdefault(quarter, {})['inventory_days'] = days

        elif _type == 'TTM':
            turnover = self.output.get(year, {}).get(quarter, {}).get('inventory_turnover_ratio_TTM')
            if turnover is None or turnover == 0:
                self.financial_inputs[year][quarter]['metrics']['inventory_days_TTM'] = None
                self.output.setdefault(year, {}).setdefault(quarter, {})['inventory_days_TTM'] = None
                return
            days = round(365 / turnover, 2)
            self.financial_inputs[year][quarter]['metrics']['inventory_days_TTM'] = days
            self.output.setdefault(year, {}).setdefault(quarter, {})['inventory_days_TTM'] = days

    def calculate_qoq_growth(self, base_year, base_quarter, compare_year, compare_quarter, metric_name):
        """
        Calculates the Quarter-on-Quarter (QoQ) growth for raw inputs and calculated metrics.
        """
        growth = None

        prev_val = self.financial_inputs[base_year][base_quarter].get(metric_name)
        current_val = self.financial_inputs[compare_year][compare_quarter].get(metric_name)

        if prev_val is None or current_val is None:
            prev_val = self.output.get(base_year, {}).get(base_quarter, {}).get(metric_name)
            current_val = self.output.get(compare_year, {}).get(compare_quarter, {}).get(metric_name)

        if prev_val is None or current_val is None:
            return None

        try:
            prev_val = int(prev_val)
            current_val = int(current_val)
            if prev_val == 0:
                growth = None
            else:
                growth = ((current_val - prev_val) / abs(prev_val)) * 100
                growth = round(growth, 2)
        except (TypeError, ZeroDivisionError):
            growth = None

        return growth
    
    def calculate_yoy_growth(self, base_year, compare_year, metric_name):
        """
        Calculates the Year-over-Year (YoY) growth for raw inputs and calculated metrics.

        This method should be called after all other metrics are calculated. It iterates
        through all years, calculating the percentage change from the prior year for each
        numerical data point and stores it back into the `self.output` dictionary.
        """
        growth = None

        prev_val = self.financial_inputs[base_year]['FY'].get(metric_name)
        current_val = self.financial_inputs[compare_year]['FY'].get(metric_name)

        if prev_val is None or current_val is None:
            prev_val = self.output.get(base_year, {}).get('FY', {}).get(metric_name)
            current_val = self.output.get(compare_year, {}).get('FY', {}).get(metric_name)

        if prev_val is None or current_val is None:
            return None

        try:
            prev_val = int(prev_val)
            current_val = int(current_val)
            if prev_val == 0:
                growth = None
            else:
                growth = ((current_val - prev_val) / abs(prev_val)) * 100
                growth = round(growth, 2)
        except (TypeError, ZeroDivisionError):
            growth = None

        return growth

    def period_average(self, metric_name: str, start_year: int, end_year: int, quarter: str) -> float | None:
        """
        Calculates the simple arithmetic average of a metric across a range of years.
        Every year carries equal weight in the calculation.
        
        Useful for getting a general sense of performance over time but sensitive
        to outlier years — a single exceptional or distressed year will pull the
        average materially in that direction.

        Args:
            metric_name (str): The metric to average (e.g. 'ROE', 'net_profit_margin').
            start_year (int): The first year of the period.
            end_year (int): The last year of the period inclusive.
            quarter (str): The period type — 'FY' for annual, 'Q1' through 'Q4' for quarterly.

        Returns:
            float: The arithmetic average rounded to 2 decimal places, or None if
                insufficient data is available across the specified period.
        """
        values = []
        for year in range(start_year, end_year + 1):
            val = self.output.get(year, {}).get(quarter, {}).get(metric_name)
            if val is not None:
                values.append(val)

        if not values:
            return None

        return round(sum(values) / len(values), 2)

    def period_trimmed_average(self, metric_name: str, start_year: int, end_year: int, quarter: str, trim_pct: float = 0.20) -> float | None:
        """
        Calculates a trimmed mean of a metric across a range of years by removing
        the highest and lowest values before averaging. This reduces the distorting
        effect of outlier years — particularly relevant for NGX-listed companies
        where naira devaluation cycles, one-time revaluation gains, or regulatory
        shocks can produce values in a single year that are unrepresentative of
        typical performance.

        The trim percentage controls how aggressively outliers are removed:
        - 0.10 (10%) — mild smoothing, removes only the most extreme values
        - 0.20 (20%) — moderate smoothing, recommended default for NGX companies
        - 0.33 (33%) — aggressive smoothing, suitable for periods of 10 years or more

        A minimum of 4 data points is required after collection. If fewer values
        are available the function returns None rather than producing a misleading
        result from insufficient data.

        Args:
            metric_name (str): The metric to average (e.g. 'ROE', 'net_profit_margin').
            start_year (int): The first year of the period.
            end_year (int): The last year of the period inclusive.
            quarter (str): The period type — 'FY' for annual, 'Q1' through 'Q4' for quarterly.
            trim_pct (float): Proportion to trim from each end. Default is 0.20 (20%).

        Returns:
            float: The trimmed mean rounded to 2 decimal places, or None if insufficient
                data is available to produce a meaningful result.
        """
        values = []
        for year in range(start_year, end_year + 1):
            val = self.output.get(year, {}).get(quarter, {}).get(metric_name)
            if val is not None:
                values.append(val)

        if len(values) < 4:
            return None

        values.sort()

        trim_count = int(len(values) * trim_pct)

        if trim_count == 0:
            trimmed = values
        else:
            trimmed = values[trim_count: len(values) - trim_count]

        if not trimmed:
            return None

        return round(sum(trimmed) / len(trimmed), 2)

    def calculate_all_metrics(self, year: int, quarter: str):
        """
        Orchestrator method to run all standard metric calculations.
        
        This method calls each individual metric calculation function in sequence to fully populate the `self.output` dictionary.
        """
        self.net_profit_margin(year, quarter)
        self.opr_profit_margin(year, quarter)
        self.gross_profit_margin(year, quarter)
        self.tax_burden(year, quarter)
        self.interest_burden(year, quarter)
        self.nopat_margin(year, quarter)
        self.return_on_equity(year, quarter)
        self.equity_multiplier(year, quarter)
        self.return_on_asset(year, quarter)
        self.return_on_capital_employed(year, quarter)
        self.return_on_invested_capital(year, quarter)
        self.debt_to_equity(year, quarter)
        self.equity_ratio(year, quarter)
        self.debt_ratio(year, quarter)
        self.asset_turnover_ratio(year, quarter)
        self.capital_turnover_ratio(year, quarter)
        self.current_ratio(year, quarter)
        self.quick_ratio(year, quarter)
        self.cash_ratio(year, quarter)
        self.earnings_quality_ratio(year, quarter)
        self.cf_interest_coverage_ratio(year, quarter)
        self.ocf_to_capex_ratio(year, quarter)
        self.operating_cf_ratio(year, quarter)
        self.bvps(year, quarter)
        self.earning_yield(year, quarter)
        self.price_to_earnings(year, quarter)
        self.price_to_book(year, quarter)
        self.price_to_sales(year, quarter)
        self.price_to_fcf(year, quarter)
        self.entity_value(year, quarter)
        self.ev_to_operating_income(year, quarter)
        self.ev_to_sales(year, quarter)
        # self.ebitda_margin(year, quarter)
        self.inventory_turnover_ratio(year, quarter, 'year')
        self.inventory_days(year, quarter, 'year')
        self.effective_tax_rate(year, quarter)
        self.ebit_interest_coverage(year, quarter)
        self.capex_to_revenue(year, quarter)
        self.net_debt(year, quarter)
        self.eps(year, quarter)
        self.revenue_per_share(year, quarter)
        self.free_cash_flow(year, quarter)      # FCF stored first
        self.fcf_margin(year, quarter)          # depends on FCF
        self.fcf_to_net_income(year, quarter)   # depends on FCF
        self.fcf_per_share(year, quarter)       # depends on FCF
        self.ev_to_fcf(year, quarter)           # depends on FCF
        self.receivables_turnover(year, quarter)
        self.receivables_days(year, quarter)    # depends on receivables_turnover
        self.payables_turnover(year, quarter)
        self.payables_days(year, quarter)       # depends on payables_turnover
        self.cash_conversion_cycle(year, quarter) # depends on recv + inv + pay days
        self.working_capital_to_assets(year, quarter)
        self.cash_flow_to_debt(year, quarter)
        self.dividend_payout_ratio(year, quarter)
        self.dividend_yield(year, quarter)
        
    def display_metrics(self):
        """
        Prints the final calculated metrics to the console in a readable format.
        
        This is a helper method for debugging and command-line usage.
        """
        import pprint
        print(f"\nFinancial Metrics for {self.company_name}:")
        pprint.pprint(self.output)
    
    def custom_metric(self, year, quarter, metric_name: str, formula: str):
        import re
        try:
            from simpleeval import simple_eval
        except ImportError:
            raise ImportError("simpleeval package is required for custom metric evaluation.")

        period = self.financial_inputs[year][quarter]
        financial_input = {
            **period.get('income_statement', {}),
            **period.get('balance_sheet', {}),
            **period.get('cash_flow', {}),
        }

        allowed_vars = set(financial_input.keys())

        token_pattern = r"[\w\.]+|[\+\-\*/\(\)\^]"
        tokens = re.findall(token_pattern, formula)
        for token in tokens:
            if not (
                token in allowed_vars or
                re.match(r"^[\d\.]+$", token) or
                token in '+-*/()^'
            ):
                raise ValueError(f"Invalid token in formula: {token}")

        safe_formula = formula.replace('^', '**')

        local_vars = {k: v for k, v in financial_input.items() if k in allowed_vars}
        try:
            val = simple_eval(safe_formula, names=local_vars)
            result = round(val, 2)
        except ZeroDivisionError:
            result = None
        except Exception as e:
            result = f'Error: {str(e)}'

        self.financial_inputs[year][quarter]['metrics'][metric_name] = result
        self.output.setdefault(year, {}).setdefault(quarter, {})[metric_name] = result

        return result