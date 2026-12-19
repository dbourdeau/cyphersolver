#!/bin/bash
# usage: two.sh digits w seed  -> "w score order"   (étape 1 : objectif 'base' seul ; étape 2 : ordre des paires, objectif complet)
R=/Users/bdudout/Documents/cypher/dechiffrements-europe/swet1921-ext2
O1=$($R/work/sa $R/work/table_base.f32 $1 $2 1.0 6 3000000 $3 4 0.2 | cut -d' ' -f3- | tr ' ' ',')
$R/work/sa2 $R/work/table.f32 $1 $2 3 300000 $3 3 0.3 $O1
