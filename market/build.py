"""Anchor renewal scenarios in actual synthetic account economics, not invented matches."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import numpy as np
import pandas as pd
from scipy.stats import t
from statsmodels.regression.linear_model import OLS
from report import sql, publish, view, row, card

HERE=Path(__file__).resolve().parent


def market():
    rng=np.random.default_rng(380)
    week=np.arange(1,105)
    price=rng.choice(np.arange(18.5,29.51,.5),size=len(week))
    quotes=np.round(23+rng.normal(0,1.5,(104,3)),2)
    reference=np.median(quotes,axis=1)
    units=rng.poisson(780*(price/23)**-1.6*(reference/23)**.75*np.exp(rng.normal(0,.075,104)))
    return pd.DataFrame(dict(week=week,own=price,discounted_units=units,competitor_a=quotes[:,0],
                             competitor_b=quotes[:,1],competitor_c=quotes[:,2]))


def main():
    panel=sql(HERE,panel=market())
    assert np.allclose(panel.benchmark,panel[['competitor_a','competitor_b','competitor_c']].median(axis=1))
    design = np.log(panel[['own','benchmark']]).assign(intercept=1.0)
    model=OLS(np.log(panel.discounted_units),design).fit(cov_type='HC3',use_t=True)
    beta=model.params.own
    low,high=beta+np.array([-1,1])*t.ppf(.975,model.df_resid)*model.bse.own
    assert low<beta<high
    accounts=pd.read_csv(HERE.parent/'economics.csv')
    orders=pd.read_csv(HERE.parent/'orders.csv')
    assert len(orders)==996 and len(accounts)==30 and accounts.customer.is_unique
    assert orders.order_id.is_unique and orders.customer.nunique()==len(accounts)
    check=orders.groupby('customer').sum(numeric_only=True).sort_index()
    assert np.allclose(check.list_cents-check.discount_cents-check.goods_cents-check.freight_cents-check.service_cents,
                       accounts.sort_values('customer').contribution.to_numpy()*100)
    ref=float(panel.benchmark.tail(13).median())
    records=[]
    for case in accounts.itertuples():
        paid=case.revenue/case.units
        for scenario,price in [('Current',paid),('List',case.gross/case.units),
                               ('Market',ref),('Target',case.direct_cost/(.80*case.units))]:
            for sensitivity,elasticity in [('Estimate',beta),('More responsive',low),('Less responsive',high)]:
                units=case.units*(price/paid)**elasticity
                contribution=(price-case.direct_cost/case.units)*units
                records.append(dict(customer=case.customer,scenario=scenario,sensitivity=sensitivity,
                                    price=price,market=ref,gap=price/ref-1,units=units,
                                    contribution=contribution,change=contribution-case.contribution,
                                    in_range=int(panel.own.min()<=price<=panel.own.max())))
    all_cases=pd.DataFrame(records)
    assert np.allclose(all_cases.query("scenario=='Current'").change,0,atol=1e-7)
    assert len(all_cases)==360
    views=[]
    focus=all_cases.query("customer=='C15'")
    for label in ['Estimate','More responsive','Less responsive']:
        d=focus[focus.sensitivity==label]
        a,b,c,m=list(d.itertuples())
        views.append(view(label,'C15 contribution under four renewal prices',
            [row(r.scenario,r.contribution,'$') for r in d.itertuples()],
            [card('Elasticity',f'{dict(zip(["Estimate","More responsive","Less responsive"],[beta,low,high]))[label]:.2f}'),
             card('Market unit',f'${ref:.2f}'),card('Target unit',f'${m.price:.2f}'),card('Volume at target',f'{m.units:.0f}')],
            f'At a 20% margin the required price is {m.gap:.1%} above the synthetic benchmark. Estimated demand changes from {a.units:.0f} to {m.units:.0f} units. Test consolidated freight before requoting.',
            ['Price basis','Per unit','Vs market','Units','Contribution'],
            [[r.scenario,'$'+str(Decimal(str(round(r.price,9))).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)),
              f'{r.gap:+.1%}',f'{r.units:.0f}',f'${r.contribution:,.0f}'.replace('$-','-$')] for r in d.itertuples()],
            'All costs scale with units, including delivery and support. Volumes are expected values rounded for display. This is a sensitivity test, not a validated customer forecast.'))
    output=all_cases.query("sensitivity=='Estimate'").copy()
    publish(HERE,views,output,{'market_weeks':panel,'sensitivity':all_cases,
        'regression':pd.DataFrame({'term':model.params.index,'coefficient':model.params.values,'robust_se':model.bse.values})},
        f'{beta:.2f} elasticity','Would a higher price repair the C15 loss?',
        'Returning C15 to list price covers direct costs but misses a 20% margin. Compare a new quote with the market and test the risk of losing volume.',
        ['Reconciled 996 order IDs and 30 customer contributions to the existing case. The order file has no historical market series. A separate fictional 104 week panel varies the price independently and simulates three like for like offers per week.',
         f'OLS of log weekly units on log own price and log median competitor price gave elasticity {beta:.2f} (95% HC3 interval {low:.2f} to {high:.2f}). This is a synthetic pooled response, not measured C15 behaviour.',
         'Reference = median of the last 13 weekly medians. Scenario units = base units times (quote / base price) raised to the elasticity. Target price = direct cost per unit / 0.8. Calculations use unrounded prices, unlike the original cent ceiling.',
         'The response scenarios use coefficient interval endpoints, not prediction limits. Check the in_range flag for extrapolation and pilot changes with real quotes. The market series cannot validate the original distributor assumptions.'],
        'customer','scenario',['contribution','change','units','price'])


if __name__=='__main__':
    main()
