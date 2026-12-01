import csv
import json
import math
import html
from datetime import date
from decimal import Decimal,ROUND_HALF_EVEN,ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

def inclusive_tax_invoice_fragment_primitive(data):
    from decimal import Decimal,ROUND_HALF_UP
    gross=Decimal(data['gross']).quantize(Decimal('.01'),rounding=ROUND_HALF_UP);net=(gross/(1+Decimal(data['rate']))).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
    return {'gross':format(gross,'.2f'),'net':format(net,'.2f'),'vat':format(gross-net,'.2f')}


with Path("staging/inputs/inclusive-invoice.csv").open(newline="",encoding="utf-8") as h:
    rows=list(csv.DictReader(h))
policy=json.loads(Path("assets/tax-currency.json").read_text())
if len(rows)!=1 or policy["minor_digits"]!=2:raise ValueError("One invoice and two-decimal currency policy required")
gross=Decimal(rows[0]["gross"]);rate=Decimal(rows[0]["rate"])
if not gross.is_finite() or not rate.is_finite() or rate<0:raise ValueError("Finite inclusive amount and nonnegative declared rate required")
result=inclusive_tax_invoice_fragment_primitive(rows[0]);Path("outputs").mkdir(exist_ok=True)
if Decimal(result["net"])+Decimal(result["vat"])!=Decimal(result["gross"]):raise ValueError("Invoice tax subtotal does not reconcile")
with Path("outputs/invoice-breakdown.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["currency","rounded_gross","net","tax","declared_rate"]);w.writerow([policy["currency"],result["gross"],result["net"],result["vat"],rows[0]["rate"]])
from xml.etree.ElementTree import Element,SubElement,tostring,register_namespace
cac='urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2';cbc='urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2';register_namespace('cac',cac);register_namespace('cbc',cbc)
root=Element('{'+cac+'}TaxSubtotal');SubElement(root,'{'+cbc+'}TaxableAmount',currencyID=policy["currency"]).text=result["net"];SubElement(root,'{'+cbc+'}TaxAmount',currencyID=policy["currency"]).text=result["vat"];category=SubElement(root,'{'+cac+'}TaxCategory');SubElement(category,'{'+cbc+'}Percent').text=str(rate*100);scheme=SubElement(category,'{'+cac+'}TaxScheme');SubElement(scheme,'{'+cbc+'}ID').text='VAT'
Path("outputs/tax-subtotal.xml").write_bytes(tostring(root,encoding='utf-8',xml_declaration=True)+b'\n')
Path("outputs/rounding-control.txt").write_text("Inclusive invoice cent control\nOriginal gross="+rows[0]["gross"]+"; rounded gross="+result["gross"]+"\nNet="+result["net"]+"; tax="+result["vat"]+"; difference=0.00\nROUND_HALF_UP applied to gross and net; tax derived as difference. Supplied rate only.\n")
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
