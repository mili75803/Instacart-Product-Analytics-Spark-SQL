def assert_non_null(df, cols):
    for c in cols:
        n = df.filter(df[c].isNull()).count()
        assert n == 0, f"NULL check failed for {c}: {n} nulls"

def assert_unique(df, key_cols):
    total = df.count()
    distinct = df.select(*key_cols).distinct().count()
    assert total == distinct, f"Uniqueness failed for {key_cols}: {total-distinct} duplicates"

def assert_fk(child_df, child_key, parent_df, parent_key):
    missing = (
        child_df.select(child_key).distinct()
        .join(parent_df.select(parent_key).distinct(),
              child_df[child_key] == parent_df[parent_key],
              "left_anti")
        .count()
    )
    assert missing == 0, f"FK check failed: {missing} {child_key} values not in parent"