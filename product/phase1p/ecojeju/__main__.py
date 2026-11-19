"""고정 데이터·허용 연산 CLI. 임의 경로·SQL·Python 입력은 지원하지 않는다."""
import argparse
import json
import sys
from .engine import EngineError, compare
from .jeju import load_jeju


def main():
    parser=argparse.ArgumentParser(description='EcoJeju 승인 전 읽기 전용 분석; 공식 게이트 NO_GO')
    parser.add_argument('operation', choices=['catalogue','query','aggregate','quality','compare-self'])
    parser.add_argument('--region')
    parser.add_argument('--group-by')
    parser.add_argument('--sum-column')
    parser.add_argument('--limit',type=int,default=200)
    parser.add_argument('--offset',type=int,default=0)
    args=parser.parse_args()
    if (args.region is not None and args.operation not in {'query','aggregate'}) or ((args.group_by is not None or args.sum_column is not None) and args.operation!='aggregate') or ((args.limit!=200 or args.offset!=0) and args.operation!='query'):
        parser.error('이 연산에서 사용하지 않는 옵션')
    try:
        ds=load_jeju()
        if args.operation=='catalogue': result=ds.catalogue()
        elif args.operation=='query':result=ds.query(args.region,args.limit,args.offset)
        elif args.operation=='aggregate':result=ds.aggregate(args.group_by,args.region,args.sum_column)
        elif args.operation=='quality':result=ds.quality()
        else:result=compare(ds,ds)
    except EngineError as exc:
        print(json.dumps({'status':exc.code,'message':str(exc),'official_data_gate':'NO_GO'},ensure_ascii=False),file=sys.stderr)
        return 2
    print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))
    return 0

if __name__=='__main__':
    sys.exit(main())
